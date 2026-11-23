# Hands-on 1: the reproducibility ladder

Module 2 · in pairs · 13:40–14:30. Each of you works on your own VPS and your partner checks your result at the end.

You inherit a colleague's EuroSAT triage project. It "works on my machine". Your job is to climb five rungs until **someone else** can get the same result from what you hand over. Each rung pins down one more term of

> **result = code + data + config + environment + randomness + context**

Stuck on a gap? Ask your partner, the teachers, or the VS Code AI extension. The point is the ladder, not the typing.

## Setup (5 min)

Open the VPS in the browser (ThinLinc), then open VS Code and a terminal:

```bash
cd ~/mlops-workshop/2-reproducibility/1-ladder     # the unreproducible project
make batches                                       # batches 1 and 2 have landed in the bronze layer
```

Open `train.py`. Read it once from top to bottom before you change anything.

## Rung 1: randomness (8 min)

```bash
make train          # about 1 min; note the test_acc
make train          # again: same code, same data, same machine
```

The two numbers differ. Find **every** source of randomness in `train.py` (there are four). Then pin them at the top of the script:

```python
import random

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
torch.set_num_threads(4)                  # the thread count changes floating-point sums
torch.use_deterministic_algorithms(True)  # fail loudly if an op can't be deterministic
```

Run `make train` twice more. Same number? That is **repeatability**: same person, same setup.

*Think:* the script reads the zips with `os.listdir`. Is that order the same on your partner's VPS?

## Rung 2: config (8 min)

The hyperparameters are constants in the code, so every experiment is a code edit. Move them into a file. Create `configs/train.yaml`:

```yaml
seed: 42
threads: 4

model:
  width: 32

train:
  epochs: 2          # short runs for the ladder; 2-lineage/ sets 5
  batch_size: 128
  lr: 0.002
```

`triage/config.py` already loads YAML into dataclasses. In `train.py`, load the config and use it instead of the constants (delete them):

```python
import argparse
from triage.config import load_config

parser = argparse.ArgumentParser()
parser.add_argument("--config", default="configs/train.yaml")
parser.add_argument("overrides", nargs="*")       # e.g. train.lr=0.01
args = parser.parse_args()
cfg = load_config(args.config, args.overrides)
# ... then cfg.seed, cfg.threads, cfg.model.width, cfg.train.epochs, cfg.train.batch_size, cfg.train.lr
```

Try an override without touching any file: `make train ARGS="train.lr=0.01"`.

## Rung 3: environment (7 min)

```bash
cat pyproject.toml                                         # "torch", "numpy", ... but which versions?
.venv/bin/python -c "import torch; print(torch.__version__)"
uv lock --offline                                          # write uv.lock from the local cache only
grep -A1 '^name = "torch"' uv.lock                          # exact version, plus a hash for every file
rm -rf .venv && uv sync --offline                           # rebuild the environment with no network
```

`--offline` is the air-gap demo: nothing was downloaded. Now make every target use the locked environment. In the `Makefile`, replace the line `PY := .venv/bin/python` with

```make
PY := uv run --locked --offline python
```

`--locked` refuses to run if `pyproject.toml` and `uv.lock` disagree. Run `make train` once to check, and commit:

```bash
git add -A && git commit -m "Seed, config, lock"
```

## Rung 4: data (15 min)

`train.py` reads "whatever is in the folder", silently drops broken files and resizes odd ones, and splits with a fresh shuffle. Replace that with the data pipeline: **bronze** (exactly what landed, read-only) → **silver** (validated) → **gold** (the split the model trains on).

```bash
make data           # fails: the pipeline has three gaps
```

Fill the gaps in order, running `make data` after each one (about 10 lines in total; each is marked `TODO` in `pipeline/`):

- **(a) `pipeline/bronze.py`, bronze verification.** Check every landed batch's md5 against the manifest and refuse on a mismatch.
- **(b) `pipeline/silver.py`, a validation rule.** Reject images that aren't 64 × 64 × 3. Batch 2 contains a planted one, so read the error `make data` gives before you fill (b).
- **(c) `pipeline/gold.py`, a deterministic split.** Sort, then shuffle with a seeded generator. Before you fill it, run `make data` twice and compare the gold sha256.

Check each gap:

```bash
make data && make data                    # (c): the gold sha256 is identical both times
cat data/silver/rejected.txt              # (b): two rejected files, with the reason
cp -r ~/mlops-data/bronze /tmp/tampered && chmod -R u+w /tmp/tampered
printf x >> /tmp/tampered/batch_02.zip
make data BRONZE=/tmp/tampered            # (a): must refuse, naming batch_02.zip
```

Then train on gold. In `train.py`, replace everything from "Read every image" to the split with

```python
from triage.data import load_gold

x_train, y_train = load_gold("train")
x_test, y_test = load_gold("test")
```

Run `make train`, then commit:

```bash
git add -A && git commit -m "Train on the gold layer"
```

## Rung 5: the partner check (7 min)

**Reproducibility** means someone else gets the same result **from only what you handed over**: your commit plus the bronze batches (every VPS has the same ones). Swap seats. On your partner's VPS:

```bash
cd /tmp && rm -rf check && git clone ~/mlops-workshop check && cd check/2-reproducibility/1-ladder
uv sync --offline && make data && make train
```

Write down the **gold sha256** (first 8 characters) and the **test_acc**, and compare them with what your partner got in their own checkout.

**Pass** = identical gold sha256 **and** test accuracy within **±0.5 percentage points**. The teachers have the reference gold hash for batches 1–2 on the slide.

Didn't pass? Find the term of the equation that leaked: an uncommitted file, a hard-coded path, a different split…

## Stretch: a container

Pin the last term of the environment: build a Docker image that trains. This is the first half of the [take-home exercise](take-home.md).

## Before hands-on 2

Everyone continues from the same starting point, the folder `2-lineage/` next door (this ladder, solved, plus the scaffolding for hands-on 2):

```bash
git add -A && git commit -m "My ladder"      # keep your work
cd ../2-lineage
```
