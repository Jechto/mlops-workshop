# Module 2: Reproducibility (instructor notes)

Module 2 (Day 1, 13:00–16:00) is the first module on the participant VPS. Both hands-on exercises are done in pairs, each partner on their own VPS. Slides: [`instructor/slides/02-reproducibility.md`](../slides/02-reproducibility.md). The layout and the running example project are described in the [root README](../../README.md).

| File | What it is | Who uses it |
|---|---|---|
| [`hands-on-1-ladder.md`](../../2-reproducibility/hands-on-1-ladder.md) | The 5-rung reproducibility ladder: randomness → config → environment → data → partner check | Participants, 13:40–14:30, in `1-ladder/` |
| [`hands-on-2-lineage.md`](../../2-reproducibility/hands-on-2-lineage.md) | MLflow logging with lineage tags, batch 3 lands, register a model version, the detective task | Participants, 15:15–15:50, in `2-lineage/` |
| [`take-home.md`](../../2-reproducibility/take-home.md) | Optional: containerise training, then reproduce a registered model from its lineage alone | Participants, after the day |

## Project folders

Each is a complete project. The step from one folder to the next is the solution of one hands-on (`diff -r 1-ladder 2-lineage`).

| Folder in `2-reproducibility/` | State |
|---|---|
| `1-ladder/` | The unreproducible project: `train.py` reads the zips from `~/mlops-data/bronze` with constants, no seeds and a fresh shuffle; no `configs/`, no `uv.lock`; `make` uses `.venv/bin/python`; the pipeline has the three gaps (a)–(c). |
| `2-lineage/` | Hands-on 1 solved (seeded, `configs/train.yaml`, `uv.lock`, `make` via `uv run --locked --offline`, gaps filled, training on gold) + `triage/lineage.py` and five MLflow `TODO`s in `train.py`. `epochs` goes from 2 (ladder) to 5. |
| `solution/` | Hands-on 2 solved: every run logs params, metrics, lineage tags (incl. `git.path`, the project folder), the effective config and the model. `3-monitoring/start/` builds on it. |

## Reference values

Measured with the `2-lineage/` pipeline and `train.py` (4 threads). Test accuracy is from a laptop; cross-VPS bit-identity is **not yet verified**, so the partner check keeps the ±0.5 pp tolerance.

| Data version | Gold (test / val / train) | gold sha256 | Config | test_acc | Time on a VPS (estimate) |
|---|---|---|---|---|---|
| batches 1–2 | 492 / 492 / 3,944 | `188fff1a…` | `train.epochs=2` (the ladder) | 54.5% | ~45 s |
| batches 1–2 | same | `188fff1a…` | default (5 epochs) | 68.5% | ~1.7 min |
| batches 1–3 | 739 / 739 / 5,914 | `f76a6207…` | default | 68.6% | ~2.5 min |

Silver rejects exactly two files from batch 2: `Highway_corrupt_1.jpg` (unreadable) and `Residential_oversize_1.jpg` (120 × 120).

Same seed and threads on one machine gave bit-identical runs, including inside the take-home's Docker image. With 1 thread instead of 4, the per-epoch numbers moved in the third decimal place and test accuracy didn't change.

## Before the day

- [ ] Every VPS is provisioned as in [`instructor/scripts/README.md`](../scripts/README.md): `~/mlops-data/inbox` built with `build_inbox.py`, batches 1 and 2 landed, the repo at `~/mlops-workshop` on `main`, a `.venv` in every project folder, the uv cache warmed for the offline lock in rung 3, and the `python:3.12-slim` and `ghcr.io/astral-sh/uv:0.12` images pulled (take-home).
- [ ] On one VPS, in `2-reproducibility/1-ladder`: `make train` runs; `make data` stops at gap (a).
- [ ] The reference gold sha256 above is on the partner-check slide.
- [ ] Post-its (one per participant, plus spares) and markers on the tables, and a free area on the board for the post-its.

## Run sheet

| Time | Block | Nicki | Co-teacher |
|---|---|---|---|
| 13:00–13:05 | Post-it | "Reproducible means …": alone, in silence, 5-min timer; post-its go on the board unsorted | Hand out post-its and markers before the slide |
| 13:05–13:40 | Lecture 1 | The equation, term by term; the ladder preview | Check that the VPS login page loads |
| 13:40–13:45 | Setup | First VPS use: ThinLinc, VS Code, `cd ~/mlops-workshop/2-reproducibility/1-ladder` | Help with logins |
| 13:45–14:30 | Ladder | Call the rungs on the clock: 13:53 config, 14:01 environment, 14:08 data, 14:23 partner check. In between, cluster the post-its on the board and name each cluster | Walk between pairs; gaps (a)–(c) are where people get stuck. Photograph the board once it is clustered |
| 14:30–14:45 | Break | Everyone commits, then `cd ../2-lineage` before leaving | Same |
| 14:45–15:15 | Lecture 2 | Tracking, the registry, lineage | Help people start `make mlflow` in a second terminal |
| 15:15–15:50 | Hands-on 2 | 15:35: call the detective task, even for pairs who aren't done | Walk between pairs |
| 15:50–16:00 | Wrap-up | Light the Development half of the ring; the post-it clusters against the equation (~2 min); "which term is hardest to pin down when air-gapped?" | Check every VPS rolled back (the newest `eurosat-triage` version is the batches 1–3 run); record new terms on the vocabulary sheet |

**Running late in the ladder:** anyone can jump ahead with `cd ../2-lineage` (the ladder, solved) and do the partner check from there. **Running late in hands-on 2:** skip step 2 (compare runs); never skip the detective task.

## Post-it record

Type the clustered board into this section (or a copy of it) from the photograph, the same way as the [Module 1 room record](1-room-record.md): one heading per cluster name, each post-it as written, plus a "did not fit" list. Note which terms of the equation no post-it named.

## After the day

Day 2 starts in `3-monitoring/start/`, which has all of Day 1 solved. Unfinished work stays where it is, in the participant's own Module 2 folders.
