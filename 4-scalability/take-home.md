# Module 4 · Take-home (optional)

Four exercises, in order of how much they build on today. Do any of them, in any amount. Work
in your `4-scalability/start/` folder (or in `4-scalability/solution/`), with `make mlflow` running and
Module 3's services down (`docker compose down`).

## 1. Prune bad trials early

Most HPO trials are clearly bad after one epoch. **Pruning** stops them early so the workers can
start something better.

1. In `hpo.py`, report the validation accuracy after every epoch: inside the `on_epoch` callback,
   call `trial.report(val_acc, epoch)`, then `if trial.should_prune(): raise optuna.TrialPruned()`.
2. Give the study a pruner: `optuna.create_study(..., pruner=optuna.pruners.MedianPruner(n_warmup_steps=1))`.
   Use a new study name (for example `STUDY = "eurosat-triage-hpo-pruned"`) so the two studies
   can be compared. Raise `train.epochs` to 4 for the trials, so there is something to prune.
3. Run the same number of trials with and without pruning (`make hpo TRIALS=24`).

**Question:** how many trials were pruned, how much wall-clock time did that save, and is the
best trial as good as without pruning? Compare the two studies in the Optuna dashboard.

## 2. The continuous loop: batches 8, 9 and 10

Retrain through the gate every time a new batch lands:

```bash
for b in 8 9 10; do make land BATCH=$b && make retrain; done
```

Then make a plot of **holdout accuracy against data version**. The `gate.holdout_acc` and
`data.batches` tags on each run in the `eurosat-triage` experiment hold everything you need. The
MLflow client (`mlflow.search_runs(experiment_names=["eurosat-triage"])`) returns them as a
pandas table.

**Questions:** does every new batch help? Did the gate ever reject a retrain? What tolerance
would you choose, and why?

## 3. Quantise the model

Dynamic quantisation stores the weights of linear layers as 8-bit integers:

```python
import torch
quantised = torch.ao.quantization.quantize_dynamic(model, {torch.nn.Linear}, dtype=torch.qint8)
```

PyTorch prints a deprecation warning for this API: it still works in the locked version, and its
successor is the separate `torchao` library. For the `@production` model version, measure **before and after**: file size (`torch.save` the
`state_dict` of each), latency for a batch of 256 holdout images on 1 thread, and holdout
accuracy (`triage.holdout.load_holdout`, `triage.fit.evaluate`).

**Questions:** our network is mostly convolutions, and dynamic quantisation only touches the
linear layer. What did you gain? What would static quantisation of the convolutions need (hint:
calibration data)? Would the quantised model pass the quality gate?

## 4. Distributed data parallel on a CPU

Train with PyTorch DDP on 2 processes, using the CPU backend `gloo`:

```bash
uv run --locked --offline torchrun --nproc_per_node=2 ddp_train.py
```

Write `ddp_train.py` yourself, starting from `triage/fit.py`:
`torch.distributed.init_process_group("gloo")`, wrap the model in
`torch.nn.parallel.DistributedDataParallel`, give each process its share of the training data
(`torch.utils.data.DistributedSampler`, or slice by `dist.get_rank()`), and set 2 threads per
process.

**Question:** compare its time per epoch with `make train ARGS="train.epochs=2"` (1 process,
4 threads). It isn't faster on 4 shared vCPUs. Explain why, using the communication-vs-utilisation
trade-off from the lecture. On what kind of machine would it be faster?
