# MLOps Workshop

Materials for the two-day MLOps workshop, 25–26 November 2026 at DTU Lyngby. The motto is *Build something better before building more*: Day 1 is **Better** (Introduction, Reproducibility) and Day 2 is **More** (Monitoring, Scalability).

## Layout

Everything is in this one folder, on one branch. Every exercise tells you which folder to `cd` into. There are no branches or tags to switch.

```
mlops-workshop/
├── handouts/                 the slides of every module, the day overview, the vocabulary sheet, the MLOps canvas
├── 1-introduction/           Module 1: discussion prompts, take-home worksheet (no VPS needed)
├── 2-reproducibility/        Module 2
│   ├── hands-on-1-ladder.md      instructions ...
│   ├── 1-ladder/                 ... and the project folder you work in
│   ├── hands-on-2-lineage.md
│   ├── 2-lineage/
│   ├── take-home.md
│   └── solution/                 Module 2 solved
├── 3-monitoring/             Module 3
│   ├── hands-on.md
│   ├── start/                    you work here
│   ├── solution-part1/           part 1 solved, if you get stuck
│   ├── solution/                 everything solved
│   └── take-home.md, scenario-cards, monitoring-canvas, sample-tiles/
├── 4-scalability/            Module 4
│   ├── hands-on-1-hpo.md, hands-on-2-automate.md, take-home.md
│   ├── start/                    you work here
│   ├── solution-part1/           hands-on 1 solved
│   ├── solution/                 everything solved
│   └── colleague-change.patch    a colleague's change, for hands-on 2
└── instructor/               the teachers' material (slide sources, notes, VPS setup): you don't need it
```

Each project folder is a complete copy of the running example (**automated triage of incoming satellite imagery** with a small CNN on EuroSAT RGB) at one point in the workshop. It has its own `Makefile`, `pyproject.toml`, `uv.lock` and `.venv`. Run everything with `make` from inside the folder; `make help` lists the targets.

**Stuck?** `cd` into the next folder (`solution-part1/`, `solution/`) and carry on from there. Your own work stays where it is.

## Inside a project folder

```
configs/train.yaml   the training config (override on the command line: make train ARGS="train.lr=0.01")
train.py             trains on the gold layer, logs the run and its lineage to MLflow
triage/              shared code: config, model, gold loading, lineage; the service and monitoring (Module 3)
pipeline/            the data pipeline: land, bronze verification -> silver -> gold -> data check
data/                silver and gold, derived from bronze by `make data` (one per folder, not in git)
```

A new folder has no gold yet: the instructions start with `make data` where it's needed.

## The data lives outside the repo, in `~/mlops-data`

It is shared by every project folder, so moving to the next folder never loses anything:

| Path | What it is |
|---|---|
| `~/mlops-data/inbox/` | The deliveries waiting to land: `batch_01.zip` … `batch_11.zip` + `manifest.csv` (md5 per batch) |
| `~/mlops-data/bronze/` | The landed batches, read-only, + `manifest.csv`. Batches 1–2 are landed already |
| `~/mlops-data/mlflow/` | The MLflow store (runs, registered models) behind http://localhost:5000 |
| `~/mlops-data/monitoring/` | Module 3: what the service answered (the production windows) |
| `~/mlops-data/optuna/` | Module 4: the Optuna study |

| Batch | Images | Kind | Used in |
|---|---|---|---|
| 1–2 | 2,464 + 2,466 | clean (batch 2 has two planted bad files) | landed at the start of Module 2 |
| 3 | 2,464 | clean | lands in Module 2, hands-on 2 |
| 4 | 2,464 | clean | Module 3: production window (control) |
| 5 | 2,464 | haze (covariate shift) | Module 3: production window (alarm) |
| 6 | 2,400 | label shift (mostly SeaLake/Forest) | Module 3 take-home |
| 7 | 2,456 | clean | lands in Module 4 (Automate) |
| 8–10 | 2,456 each | clean | Module 4 take-home |
| 11 | 2,456 | clean | **holdout set**, never lands (`make land BATCH=11` refuses) |

## MLflow

Most exercises need the MLflow server. Start it once, in a **second terminal**, from any project folder, and leave it running:

```bash
cd ~/mlops-workshop/2-reproducibility/solution && make mlflow     # http://localhost:5000
```

Open the web pages in Firefox by typing the full address: 5000 MLflow, 8000 the service, 9090 Prometheus, 8080 the Optuna dashboard.
