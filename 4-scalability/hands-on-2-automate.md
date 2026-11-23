# Module 4 · Hands-on 2: Automate (if time allows)

**15:20–15:50, about 20 minutes, in pairs.** Continue in your `4-scalability/start/` folder (or in `4-scalability/solution-part1/`), with `make mlflow`
still running. Module 3's services stay down.

`make check` is the pipeline any CI runner would execute: GitHub Actions, Gitea Actions, Jenkins
or a cron job would all just call it. It runs four stages and stops at the first red one:

1. **Unit tests**: does the code work? (`tests/test_units.py`)
2. **Data contract**: are gold and the holdout set what the model expects? (`tests/test_data_contract.py`)
3. **Smoke-train**: does a short training run work end to end? (`tests/test_smoke_train.py`)
4. **Quality gate**: is the candidate at least as good as production, on the **holdout set**? (`triage/gate.py`)

The **holdout set** is batch 11. It never lands in bronze, so it is never trained on, and it is
the same for every data version. That is why the gate uses it instead of the logged `test_acc`:
the gold test split changes every time a batch lands.

`make retrain` chains everything: `make data` → `make train` → `make check` → register the new
model version → move the `@production` alias to it. It stops at the first red step.

## 1. Run the pipeline (3 min)

```bash
make check
```

Stages 1–3 pass. Stage 4 fails: the quality gate isn't written yet.

## 2. Write the quality gate (7 min)

Open `triage/gate.py` and fill in `quality_gate` (about 5 lines):

- evaluate the candidate and the production model on the holdout set (`evaluate(model, x, y)`
  from `triage/fit.py` returns an accuracy);
- the gate **passes** unless the candidate is worse than production by more than `tolerance`;
- return `(passed, candidate_acc, production_acc)`.

Run `make check` again until stage 4 runs through, then read its output:

- **Candidate:** `make check` checks the newest run in the `eurosat-triage` experiment. That is
  yesterday's secret change from the detective task.
- **Production:** nothing has been promoted yet, so the gate compares against the newest registered
  version: version 3, the batches 1–3 run you registered again when you rolled back.

Did your secret change pass the gate? Check that the verdict matches the two accuracies and the
tolerance. A red gate here is the gate doing its job.

Then commit your gate:

```bash
git commit -am "Add the quality gate"
```

## 3. A new batch lands (5 min)

```bash
make land BATCH=7
make retrain                # about 5–6 min
make production
```

Read the output of each step as it goes past. In MLflow, open the new run and the new model
version. Check that `data.batches` includes 7, that the `gate.*` tags record both holdout
accuracies, and that `@production` now points at the new version.

Promotion moves the alias in the registry. The `/predict` service from Module 3 isn't running
(Compose is down). When it starts, it loads the newest registered version. From now on that is
the `@production` one, because `make retrain` only registers a version after the gate has passed.
(Yesterday you registered versions by hand. Who checked those?)

## 4. A colleague's change (5 min)

A colleague has sent a change, `colleague-change.patch` in the folder above yours: "vertical flips for
augmentation, because satellite tiles have no up". Apply it to your project and try it out:

```bash
patch -p1 < ../colleague-change.patch
make retrain                # about 5–6 min
make production
```

- Which stages pass, and which one stops it?
- Did `@production` move?
- Read the colleague's diff (`git diff`, or `cat ../colleague-change.patch`). What is the bug? Why did the unit tests
  and the smoke-train not catch it? Which test would have caught it earlier?

Take the change out again when you are done:

```bash
patch -R -p1 < ../colleague-change.patch
```

## If you are stuck

`../solution/triage/gate.py` has our gate; `diff triage/gate.py ../solution/triage/gate.py` compares it
with yours.
