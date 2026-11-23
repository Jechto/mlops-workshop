# Module 4 · Hands-on 1: running many experiments

**13:40–14:30, in pairs.** One VPS runs, both of you predict and discuss.

You will find out how many runs your machine can do at once, and then let an optimiser choose
which runs to do.

## 0. Setup (5 min)

**Stop Module 3's services first.** Each training process peaks at about 1 GB of RAM, and MLflow
needs about 0.5 GB. Four runs plus MLflow use more than half of your 7.8 GB, and the VPS has **no
swap**: if memory runs out, the kernel kills a process, and that can freeze your desktop session.

```bash
cd ~/mlops-workshop/4-scalability/start
docker compose down            # stops Module 3's service and Prometheus
make data                      # build gold for this folder
```

In a second terminal, leave MLflow running for the rest of the module. If yesterday's is no
longer running, start it again:

```bash
cd ~/mlops-workshop/4-scalability/start && make mlflow     # http://localhost:5000
```

## Part A: predict, then measure (15 min)

`configs/sweep.yaml` holds four fixed configurations: a **sweep**. You can run them in two ways
on your 4 vCPUs:

```bash
make sweep JOBS=1 THREADS=4    # one run at a time, 4 threads each
make sweep JOBS=4 THREADS=1    # four runs at once, 1 thread each
```

**1. Before you run anything,** write down your prediction: how many times faster will `JOBS=4`
be than `JOBS=1`?

| | Prediction | Measured |
|---|---|---|
| `JOBS=1 THREADS=4`: wall-clock (s) | | |
| `JOBS=4 THREADS=1`: wall-clock (s) | | |
| Speed-up (runs per minute, ratio) | | |

**2. Run both** (about 3–4 minutes each) and fill in the table. Each sweep ends with a line such
as `4 runs in 200 s wall-clock, 1.20 runs per minute`. While a sweep runs, open `htop` in a
third terminal and watch the CPU bars.

**3. Explain the gap** between your prediction and your measurement. What is the bottleneck?

**4. Thought question, never run it:** what would `make sweep JOBS=8 THREADS=1` do? (The
target refuses to run it. Work out why from the numbers above.)

Every sweep run is an ordinary training run: open MLflow, experiment `eurosat-triage-sweep`, and
check that each run has its lineage tags.

## Part B: from a sweep to hyperparameter optimisation (25 min)

A sweep runs configurations you fixed in advance. **Hyperparameter optimisation (HPO)** chooses
each new configuration from the results so far. `hpo.py` uses Optuna for that. Optuna calls our
experiment a *study* and our run a *trial*.

`hpo.py` has three gaps, about 10 lines in total. Each is marked `GAP`:

- **(a) Suggest a configuration.** Use `trial.suggest_float` and `trial.suggest_int` to set
  `cfg.train.lr` (1e-4 to 1e-2, **log scale**), `cfg.train.weight_decay` (1e-6 to 1e-2, log scale),
  `cfg.model.width` (16 to 64 in steps of 16) and `cfg.model.dropout` (0 to 0.5).
- **(b) Return the score.** Optuna maximises whatever `objective` returns: return the validation
  accuracy.
- **(c) Log the trial as an MLflow run.** Inside `mlflow.start_run(...)`: log the config as
  params (`flatten(cfg)`), set the lineage tags (`collect()`) plus `optuna.trial`, train with
  `fit(...)`, and log the model with `mlflow.pytorch.log_model(...)`, including its
  `input_example` (MLflow needs one to export the model). Look at `train.py`: it does exactly
  this for a single run.

The Optuna docs are at <https://optuna.readthedocs.io>. If you are stuck on syntax, the VS Code AI
extension is fine to use here.

Then, in a third terminal, start the dashboard, and start the optimisation:

```bash
make optuna-dashboard          # http://localhost:8080, leave it running
make hpo                       # 4 workers, 1 thread each, until the study has 16 trials
```

Each trial trains for 2 epochs on 1 thread, and the 4 workers run 4 trials at a time: 16 trials
take about 20 minutes on the VPS. While it runs:

1. In the **Optuna dashboard**: look at the optimisation history, the hyperparameter importance
   and the parallel-coordinate plot. Which hyperparameter matters most?
2. In **MLflow** (experiment `eurosat-triage-hpo`): sort the runs by `val_acc`. Are the trials and
   the runs the same thing seen from two tools? Check one trial's params in both.
3. **Compare the best trial with production.** In MLflow, open the run behind the newest version of
   the `eurosat-triage` model (yesterday's batches 1–3 run) next to your best trial. Which has the
   higher `val_acc`? Is that a fair comparison? (Count the epochs.) **Don't register the trial:**
   the service loads the newest registered version, and in the next hands-on a model only gets
   registered after it passes a quality gate.

You can stop `make hpo` early with Ctrl-C. The study is stored in `~/mlops-data/optuna/`, so
`make hpo` continues where it left off.

## Partner question (5 min)

> Your best run beat the baseline by 2 percentage points. Real improvement, or seed noise?

Discuss: how would you find out, and what would convince your partner? Think back to the
±0.5 pp tolerance in yesterday's partner check, and to how the best trial was chosen.

## If you are stuck

`../solution-part1/hpo.py` has our version of the three gaps; `diff hpo.py ../solution-part1/hpo.py`
compares it with yours. To carry on from there, `cd ../solution-part1 && make data`.
