# Hands-on 2: tracking and lineage

Module 2 · in pairs · 15:15–15:50. Each of you works on your own VPS.

Six months from now someone asks: *"which model made this prediction, and what was it trained on?"* **Lineage** is the recorded answer. You'll make every training run record it, watch it change when a new batch lands, and then use only lineage to find out what your partner secretly changed.

## Setup (3 min)

```bash
cd ~/mlops-workshop/2-reproducibility/2-lineage     # skip if you're already here from hands-on 1
make data                                           # this folder's pipeline; note the gold sha256
```

Start the tracking server in a **second terminal** and leave it running:

```bash
cd ~/mlops-workshop/2-reproducibility/2-lineage && make mlflow
```

Open Firefox at **http://localhost:5000** (type the full address).

## 1. Log a run (10 min)

`train.py` has five `TODO`s for MLflow: start a run, log the config as params, set the lineage tags, log metrics, log the model. `triage/lineage.py` already collects the tags. Read it first: **which term of the equation does each tag pin down?**

```bash
make train
```

Refresh http://localhost:5000, then open the `eurosat-triage` experiment and your run. Check that you can see the params, the `val_acc` curve, the **Tags** (`git.commit`, `data.batches`, `data.gold_sha256`, `env.uv_lock_sha256`, …), the config artifact and the model.

## 2. Compare runs (5 min)

```bash
make train ARGS="train.lr=0.005"
make train ARGS="model.width=16"
```

In the experiment view, tick the runs, then click **Compare**. Which values differ? Which lineage tags are identical, and why?

## 3. A new batch lands (7 min)

New imagery has arrived in the inbox.

```bash
make batches                 # batch 3 is waiting
make land BATCH=3            # copied into bronze, made read-only, appended to the manifest
make data                    # a new data version
make train                   # about 3 min; read the next step meanwhile
```

Compare this run with your first one. Which tags changed (`data.batches`, `data.bronze_manifest_md5`, `data.gold_sha256`) and which didn't (`git.commit`)? The test set changed too, so is the accuracy still comparable? (Module 4 comes back to this.)

## 4. Register a model version (3 min)

Open the run from step 3 (default config, batches 1–3), then **Artifacts → model → Register model**, and create the model `eurosat-triage`. That's version 1, and Modules 3 and 4 start from it. A **model version** points at exactly one run, and through the run's tags at its code, data, config and environment.

## 5. Detective (10 min)

**Secretly**, make one change, train, and register the result as a new version of `eurosat-triage`. Pick one:

- **Config:** `make train ARGS="..."` with one changed value.
- **Code:** edit one line in `train.py` (for example the flip probability) and train **without committing**.
- **Data pipeline:** change `SPLIT_SEED` in `pipeline/gold.py`, then `make data && make train`.

Then swap seats. Using **only** http://localhost:5000 on your partner's VPS, compare the run behind their latest model version with the run behind the version before it, and name the change.

- Which change was easy to find? Which one could you see *happened* but not *what* it was?
- What would you add to the lineage so the hard one becomes easy?

**Afterwards, roll back.** Undo the change with `git checkout -- . && make data` (run in `2-lineage/`, it only undoes changes in this folder). Then open your step-3 run again and register it as a new version of `eurosat-triage` (version 3). Tomorrow's service loads the **newest** version, so it has to be a clean one. Versions 1 and 3 now point at the same run. Is that a problem?

## Done early?

- Download a registered model's config artifact and train from it: `make train CONFIG=<downloaded file>`. Same result?
- `make data BATCHES=1,2` rebuilds gold from batches 1–2 only, even though batch 3 has landed. Does the gold sha256 match your first run's tag?
