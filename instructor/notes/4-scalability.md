# Module 4: Scalability (instructor notes)

Module 4 (Day 2, 13:00–16:00) is the last module. Both hands-on exercises are done in pairs. Slides: [`slides/04-scalability.md`](../slides/04-scalability.md). The layout and the running example project are described in the [root README](../../README.md).

| File | What it is | Who uses it |
|---|---|---|
| [`hands-on-1-hpo.md`](../../4-scalability/hands-on-1-hpo.md) | Part A: predict, then measure `make sweep` with 1 vs. 4 jobs. Part B: fill the three gaps in `hpo.py`, run Optuna with 4 workers, register the best run | Participants, 13:40–14:30, in `start/` |
| [`hands-on-2-automate.md`](../../4-scalability/hands-on-2-automate.md) | `make check`, write the quality gate, land batch 7 and `make retrain`, then the colleague's change that the gate must reject | Participants, 15:20–15:50, still in `start/` (or `solution-part1/`) |
| [`take-home.md`](../../4-scalability/take-home.md) | Optional: pruning, the continuous loop over batches 8–10, dynamic quantisation, CPU DDP | Participants, after the workshop |

## What Module 4 adds to the project

| File | What it does |
|---|---|
| `triage/fit.py` | The training loop, shared by `train.py`, `hpo.py` and the smoke test. Returns the model in eval mode, because MLflow exports it in the mode it is in when logged. |
| `configs/sweep.yaml`, `sweep.py` | `make sweep JOBS= THREADS=`: four fixed configs, 1 epoch each, experiment `eurosat-triage-sweep`. Refuses `JOBS > 4` (the JOBS=8 thought question). |
| `hpo.py` | `make hpo WORKERS= TRIALS=`: one Optuna study (`eurosat-triage-hpo`, SQLite in `$MLOPS_DATA/optuna/`), one subprocess per worker, 1 thread each, every trial an MLflow run. `make optuna-dashboard` serves it on port 8080. |
| `triage/holdout.py` | Loads batch 11 straight from the inbox (never landed), checks its md5 against the manifest, decodes it with the silver rules and caches it in `data/holdout/`. |
| `triage/gate.py` | The quality gate: candidate vs. production on the holdout set, with a tolerance. Records `gate.*` and `data.holdout_md5` tags on the candidate run. |
| `triage/registry.py` | `promote` (refuses unless the run's `gate.result` is `passed`; registers the run and moves `@production`) and `status` (`make production`). |
| `tests/` | `make check` stages 1–3: unit tests, the data contract (gold splits, batch 11 not in gold, holdout well-formed), a 1-epoch smoke-train. |
| `Makefile` | `sweep`, `hpo`, `optuna-dashboard`, `check` (4 stages), `retrain` (data → train → check → register → promote), `production`. |

**Which version is "production"?** The gate compares against the `@production` alias. Until the first `make retrain` sets it, the gate uses the newest registered version, which is also what Module 3's `/predict` service loads. `make retrain` only registers a version after the gate has passed, so from then on the newest version and `@production` are the same model.

## Project folders

| In `4-scalability/` | State |
|---|---|
| `start/` | `3-monitoring/solution/` + everything above, with gaps: `hpo.py` has gaps (a) suggest, (b) return the score, (c) log to MLflow (each raises `NotImplementedError` or logs nothing), and `quality_gate` in `triage/gate.py` raises `NotImplementedError`, so `make check` stage 4 prints `QUALITY GATE: NOT WRITTEN YET`. |
| `colleague-change.patch` (made against `start/`) | One change to `triage/fit.py`, applied with `patch -p1 < ../colleague-change.patch` and taken out with `patch -R -p1 …`: `augment()` also "flips vertically" with `flip(0)`, which reverses the order of images in an NCHW batch and so scrambles labels. Training runs, the tests pass, the gate fails. |
| `solution-part1/` | Hands-on 1 solved: `hpo.py` complete. The gate is still missing. |
| `solution/` | Hands-on 2 solved: `quality_gate` written. |

## Reference values

Measured on a laptop pinned to 4 cores (`taskset -c 0-3`), in `solution/`, gold = batches 1–3 unless noted. A VPS is slower: scale times by about 1.5.

**Part A, the sweep** (4 runs × 1 epoch):

| | Wall-clock | Runs per minute |
|---|---|---|
| `JOBS=1 THREADS=4` | 84 s, 83 s | 2.9 |
| `JOBS=4 THREADS=1` | 72 s, 75 s | 3.3 |

About **1.15×**, in line with the VPS benchmark (`vps-benchmark-results.txt`: 372 s vs. 312 s for four epochs, about 1.2×). The 4 cores are the ceiling.

**Part B, HPO:** 8 trials on 4 workers took 182 s (trials take 30–150 s each, depending on `width`), so the default 16 trials take about 6 min on the laptop and about 20 min on a VPS (estimate; 32 trials were ~40 min, too long for the slot). The best of 8 trials reached val_acc 0.656 (lr 1.3e-3, weight_decay 7e-4, width 48, dropout 0.27). Two fresh studies picked exactly the same trials: each worker's sampler is seeded.

**Automate**, simulated from the state Module 2 leaves behind: three registered versions (the batches 1–3 run, a detective-task change, then the batches 1–3 run again as the roll-back) and the detective-task change as the newest run. Hands-on 1 registers nothing. Default config, seed 42.

| Step | test_acc (logged) | Holdout: candidate vs. production | Gate |
|---|---|---|---|
| `make check`: the newest run (here the detective change `train.lr=0.005`) vs. the newest version (the batches 1–3 run) | 70.5% | 69.95% vs. 70.24% | passed (other secret changes can fail: that's fine) |
| `make land BATCH=7 && make retrain` | 70.1% | 73.45% vs. 70.24% | passed, the next version → `@production` |
| merge `colleague-change`, `make retrain` | 65.2% | 64.58% vs. 73.45% | **failed**, production stays put |

If someone registers their best HPO trial anyway, it becomes the newest version and so the gate's baseline (and what `/predict` would load): the best of 8 trials scored only 64.4% on the holdout set after 2 epochs. Then the batch-7 retrain passes against 64.4% instead of 70.2%, and the rest still works.

Stages 1–3 of `make check` pass with the colleague's change: only the quality gate catches it.

**Memory** (peak resident memory, measured with `/usr/bin/time` and by sampling `ps`):

| Process | Peak |
|---|---|
| `make mlflow` (one web worker, GenAI job runners off) | 0.5 GB (2.2 GB with MLflow's defaults) |
| `make train` (4 threads) | 0.85 GB |
| one HPO trial (1 thread, width 64) | 1.05 GB |
| `make hpo WORKERS=4` + MLflow, everything together | 4.3 GB |

`triage/fit.py` converts images to float one batch at a time and computes the normalisation statistics in chunks, so memory doesn't grow with the training set. Results are bit-identical to converting everything up front.

**The tolerance (0.02).** Seed noise on the holdout set, default config, batches 1–3 + 7, 5 epochs:

| | Holdout accuracy |
|---|---|
| seeds 1–6 | 75.5%, 75.8%, 71.8%, 76.3%, 73.7%, 74.9% (sd about 1.6 pp) |
| seeds 1–2 with the colleague's change | 65.8%, 69.1% |

0.02 is about one seed-sd: the colleague's change fails by a wide margin, while an honest retrain with an unlucky seed can still fail. That trade-off is the tolerance question in the take-home.

## Before the day

- [ ] Every VPS has batch 11 in `~/mlops-data/inbox` (it never lands) and `optuna`/`optuna-dashboard` in every synced `.venv`.
- [ ] On one VPS, in `4-scalability/start/` with Compose down: `make sweep JOBS=4 THREADS=1` finishes, `make hpo` stops at gap (a), and `make check` reaches stage 4 and prints `NOT WRITTEN YET`.
- [ ] On the same VPS, in `4-scalability/solution/`: `make land BATCH=7 && make retrain` promotes a version, then `patch -p1 < ../colleague-change.patch` + `make retrain` fails at the gate and `make production` is unchanged (`patch -R -p1 < ../colleague-change.patch` afterwards). This lands batch 7, so use a spare VPS or `MLOPS_DATA=` pointing at a copy of `~/mlops-data`.
- [ ] The measured sweep numbers are on the "About 1.2×" reveal slide.

## Run sheet

| Time | Block | Nicki | Co-teacher |
|---|---|---|---|
| 13:00–13:40 | Lecture 1 | Motto callback, the four axes (show of hands), speed targets per modality, compute, cloud vs. enclave, bottlenecks | Check that everyone has run `docker compose down` |
| 13:40–14:30 | Hands-on 1 | 13:45 predictions written down before anyone runs; 14:00 reveal; 14:05 start Part B; 14:25 partner question | Walk between pairs; gap (c) is where people get stuck; watch for anyone trying `JOBS=8` |
| 14:30–14:45 | Break | `make hpo` can keep running | Same |
| 14:45–15:20 | Scheduling | Lecture, then the 8-GPU sharing-rules discussion at the tables | Collect the tables' rules on the board |
| 15:20–15:50 | Automate | Short lecture, then the hands-on; 15:40 call step 4 (the colleague's change) even for pairs who aren't done | Walk between pairs |
| 15:50–16:00 | Wrap-up | The whole ring, post-its from Module 1, one thing to do first | |

**Running late in hands-on 1:** `cd ../solution-part1 && make data` and run `make hpo` for the dashboard. **Running late before Automate:** do steps 3–4 as an instructor demo and move the hands-on to the take-home.
