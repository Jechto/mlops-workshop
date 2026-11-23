# Module 3: Monitoring (instructor notes)

Module 3 (Day 2, 09:00–12:00) puts yesterday's registered model version behind a service and watches it at the four monitoring layers. The hands-on is done in pairs, each partner on their own VPS; the group exercise is done at the tables, on paper. Slides: [`slides/03-monitoring.md`](../slides/03-monitoring.md). The layout and the running example project are described in the [root README](../../README.md).

| File | What it is | Who uses it |
|---|---|---|
| [`hands-on.md`](../../3-monitoring/hands-on.md) | Start the service, instrument it (system/service layers), drift without labels (data/model layers), labels arrive | Participants, 09:40–10:30, in `start/` |
| [`scenario-cards.md`](../../3-monitoring/scenario-cards.md) / `.pdf` | Four example systems (aerial triage, document routing, network anomalies, speech transcription) | Print one set per table |
| [`monitoring-canvas.md`](../../3-monitoring/monitoring-canvas.md) / `.pdf` | The canvas: per layer signal, reference, threshold, who, action; label lag; enclave | Print on A3, one per table plus spares |
| [`take-home.md`](../../3-monitoring/take-home.md) | Optional: Grafana dashboard, Evidently report (batches 5 and 6), alert rule, retrain on batch 5 | Participants, after the day |
| [`sample-tiles/`](../../3-monitoring/sample-tiles/) | Four EuroSAT tiles from batch 4 for "Try it out" in `/docs` | Participants, step 0 |

Rebuild the PDFs after editing:

```bash
uv run instructor/handout-src/build_overview.py 3-monitoring/scenario-cards.md 3-monitoring/monitoring-canvas.md
```

## What Module 3 adds to the project

| Path | What it is |
|---|---|
| `triage/serve.py` | The FastAPI service: loads `models:/eurosat-triage/<latest>` (or `MODEL_VERSION=n`) from MLflow, `POST /predict`, `/health`, `/metrics`; logs every answer to `~/mlops-data/monitoring/` (shared by every project folder) |
| `triage/traffic.py` | `make traffic BATCH=n`: replays a batch (from the inbox, or bronze if it has landed) without labels, with ~1 malformed request per 150; records the time span and a receipt as a production window |
| `triage/drift.py` | `make drift`: six image features, KS per feature, PSI of predicted classes, mean confidence, against the reference data found through the run's `data.batches` tag; writes `~/mlops-data/monitoring/latest.json` |
| `triage/labels.py` | `make labels BATCH=n`: matches the batch's labels to the window's predictions through the receipt; accuracy and per-class recall |
| `triage/window.py` | Shared: paths, decoding with silver's rules, windows, reference data |
| `serve.Dockerfile`, `compose.yaml`, `monitoring/prometheus.yml` | `make serve` / `make stop` / `make logs`: the service and Prometheus on the host network (`localhost:8000`, `localhost:9090`); the service reaches MLflow at `localhost:5000`; `triage/` is mounted and reloaded on save. The Compose project is named `mlops-workshop` in every folder, so `make serve` in another folder replaces the running service. |

## Project folders

| Folder in `3-monitoring/` | State |
|---|---|
| `start/` | `2-reproducibility/solution/` + everything above. `triage/serve.py` has three `TODO`s (request counter by predicted class, latency histogram, error counter); `triage/drift.py` has gaps (a) features, (b) KS, (c) PSI. The service runs and `/metrics` already shows process metrics and the drift gauges. |
| `solution-part1/` | Part 1 solved (`serve.py`). |
| `solution/` | Part 2 solved (`drift.py`). `4-scalability/start/` builds on it. |

## Reference values

Measured on a workstation serving the newest registered version, which after Module 2's roll-back is the default config on batches 1–3 (test_acc 68.6%; version 3, the same run as version 1), reference data 7,392 images.

| Window | max KS (brightness) | KS contrast r/g/b | PSI | mean confidence | accuracy (`make labels`) |
|---|---|---|---|---|---|
| reference | | | | 0.693 | test_acc 0.686 |
| batch 4 (clean) | 0.026 | 0.021 / 0.019 / 0.013 | 0.002 | 0.699 | 0.713 |
| batch 5 (haze, α = 0.1) | **0.260** (r 0.17, g 0.26, b 0.24) | 0.072 / 0.052 / 0.031 | 0.143 (watch) | 0.607 | **0.597** |
| batch 6 (label shift, take-home) | 0.44 | 0.52 / 0.51 / 0.52 | 1.22 (act) | 0.776 | **0.766** (up) |

- **Batch 5:** brightness alarms, contrast stays mostly below 0.1, PSI is in the watch zone, confidence drops. Accuracy drops ~11 pp, and Forest (0.32) and Highway (0.11) break. The service layer sees nothing. That is the point of the debrief slide.
- **Batch 6:** a label shift, but the inputs drift too (SeaLake and Forest tiles are dark and flat), and accuracy *rises* because those classes are easy. This is the take-home's "is every alarm an action?" case.
- **Evidently** (take-home, default preset, normalised Wasserstein for n > 1000) flags 6 of 7 columns on batch 5, including contrast_r/g. A good discussion of which test and threshold you choose.
- **Haze strength:** `HAZE_ALPHA` in `tools/build_inbox.py`. Swept on batch 4's tiles: α 0.1 → accuracy 0.60, KS 0.25, PSI 0.13; 0.15 → 0.47, 0.36, 0.51; 0.2 → 0.36, 0.48, 1.36; 0.4 → 0.25, 0.86, 3.67 (collapse).
- A VPS that skipped Module 2's roll-back serves the detective's changed version: different PSI/accuracy numbers, and KS changes only if that version's `data.batches` differ (KS depends on the reference data, not the model). `GET /health` shows which version is live; `make stop && make serve MODEL_VERSION=1` fixes it for the day.

Timings: `make traffic` takes 10–30 s per batch on a workstation (expect ~1 min on a VPS); the first `make drift` per model version takes ~10 s extra to build the reference cache. The first `make serve` builds the image (~4 min with network); provisioning must pre-build it.

## Before the day

- [ ] Every VPS is provisioned as in [`instructor/scripts/README.md`](../scripts/README.md), which for Module 3 means: `docker compose build` run once in `3-monitoring/start/` (the `eurosat-triage-api` image, ~3.5 GB), `prom/prometheus:v3.16.0` and `grafana/grafana:13.3.1` pulled, the `.venv` synced in every Module 3 folder (pandas 2.3.3 for evidently), and the inbox built with `HAZE_ALPHA = 0.1` (batch 5 md5 `e43524d8…`).
- [ ] On one VPS with a registered model, in `3-monitoring/start/`: `make serve`, `make traffic BATCH=4`, check the target is UP at http://localhost:9090; `make drift` stops at gap (a). Then in `3-monitoring/solution/`: `make serve`, and the hands-on runs through and matches the table above.
- [ ] Morning of Day 2: on every VPS the newest `eurosat-triage` version is the batches 1–3 run (Module 2's wrap-up checks this; `make serve` then `curl localhost:8000/health` shows the version it loaded).
- [ ] Print the scenario cards (one set per table) and the canvas on A3 (one per table + spares). Sticky notes for the gallery walk.

## Run sheet

| Time | Block | Nicki | Co-teacher |
|---|---|---|---|
| 09:00–09:40 | Lecture 1 | Deployment bridge, four layers, green system/wrong model, label lag exercise, drift (one signal per modality), metrics | Ask everyone to log in to the VPS and start `make mlflow` during the lecture; check `make serve` on a few machines |
| 09:40–09:45 | Setup | `cd ~/mlops-workshop/3-monitoring/start`, `make serve` | "permission denied" on Docker = log out and in; "no registered version" = register one in MLflow |
| 09:45–10:00 | Part 1 | 09:58: call `make traffic BATCH=4` for everyone, done or not | Walk between pairs; `cd ../solution-part1 && make serve` for the stuck |
| 10:00–10:20 | Part 2 | 10:12: call batch 5 | Gap (c) is where people get stuck (eps, bincount) |
| 10:20–10:30 | Part 3 | Debrief slide: fill in the room's numbers | Collect two pairs' numbers for the board |
| 10:30–10:45 | Break | Leave services running | |
| 10:45–11:30 | Group exercise | Hand out cards and canvases; call the gallery walk at 11:10 and the comparison at 11:25 | Photograph every canvas before the gallery walk |
| 11:30–12:00 | Lecture 3 + discussion | Goldilocks, action ladder, labels in an air gap, retraining, shadow/canary; discussion from the canvases; benign shift prompt | Record new terms on the vocabulary sheet |

**Running late in the hands-on:** skip part 1's queries (everyone runs `cd ../solution-part1 && make serve` at 10:00). Never skip part 3: the labels are where the "green system, wrong model" message lands.

## After the day

Module 4 starts in `4-scalability/start/` after lunch. The production windows live in `~/mlops-data/monitoring/`, shared by every folder, so changing folders keeps them. `make stop` frees ports 8000 and 9090 when they're not needed.
