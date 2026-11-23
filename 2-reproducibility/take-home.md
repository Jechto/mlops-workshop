# Take-home: reproduce a model from its lineage alone

Module 2 · optional · about 60–90 minutes on your VPS. Work in your `2-reproducibility/2-lineage/` folder (or in `2-reproducibility/solution/`), with at least two registered versions of `eurosat-triage` in MLflow (http://localhost:5000; start the server with `make mlflow`).

## Part 1: containerise training (30 min)

The last term of the environment that `uv.lock` doesn't pin is everything *under* Python: the OS, the system libraries, the Python build itself. A container pins those too.

1. In your project folder, write `train.Dockerfile` that
   - starts from `python:3.12-slim` and copies in uv (`COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv`);
   - copies `pyproject.toml`, `uv.lock` and `.python-version` **first**, then runs `uv sync --frozen --no-dev` (why first? why `--frozen`?);
   - then copies the code (`triage/`, `pipeline/`, `configs/`, `train.py`) and runs `train.py`.

   Add a `.dockerignore` so `.venv/` and `data/` aren't sent to the build.
2. Build it and train inside it, with gold mounted read-only and the host's MLflow server reachable:

   ```bash
   docker build -f train.Dockerfile -t eurosat-train .
   docker run --rm --network host -v "$PWD/data/gold:/app/data/gold:ro" \
     -e GIT_COMMIT=$(git rev-parse HEAD) -e GIT_DIRTY=false -e GIT_PATH=$(git rev-parse --show-prefix) eurosat-train
   ```

   There is no `.git` in the image, so `triage/lineage.py` reads the commit (and the folder) from `GIT_COMMIT` and `GIT_PATH`. Who guarantees that this value is true?
3. Compare the container run with a `make train` run on the same gold, in MLflow. Identical, within ±0.5 pp, or neither?

## Part 2: reproduce a registered model from its lineage alone (45 min)

Pick **version 1** of `eurosat-triage`, the run from hands-on 2, step 3. Pretend its author has left: you may use **only** what MLflow recorded.

1. From the model version, go to its run. Write down `git.commit`, `git.path`, `git.dirty`, `data.batches`, `data.gold_sha256` and `env.uv_lock_sha256`, and download the `config/` artifact.
2. Check out that exact code in a separate worktree:

   ```bash
   git worktree add ~/repro <git.commit>
   cd ~/repro/<git.path>                     # the project folder the run was trained in
   sha256sum uv.lock                         # equals env.uv_lock_sha256?
   ```
3. Rebuild the data version. If more batches have landed since (Module 4 lands batch 7), bronze no longer matches the run, so pick the batches it used:

   ```bash
   make data BATCHES=<data.batches>          # gold sha256 equals data.gold_sha256?
   ```
4. Build the image at that commit (Part 1's Dockerfile may not exist there; copy it in) and train with the downloaded config mounted in:

   ```bash
   docker run --rm --network host -v "$PWD/data/gold:/app/data/gold:ro" \
     -v ~/Downloads/config:/cfg:ro -e GIT_COMMIT=<git.commit> -e GIT_DIRTY=false -e GIT_PATH=<git.path> \
     eurosat-train --config /cfg/train.yaml
   ```
5. Compare `test_acc` with the registered run. Did you reproduce it within ±0.5 pp?

Write down every place where you had to **guess**. Each guess is a gap in the lineage. Typical ones: a run with `git.dirty = true`, the Python build, the CPU.

Clean up: `cd ~/mlops-workshop && git worktree remove ~/repro`.

## Optional reading: what we built vs. the usual tools

- **Hydra** (https://hydra.cc) does what `triage/config.py` does, plus config groups, multiruns and composition. When would you switch?
- **DVC** (https://dvc.org) versions data files next to Git and has pipelines (`dvc.yaml`, `dvc repro`). Compare it with our medallion layers: which one fits data that *arrives as a stream* of batches into an air-gapped enclave?

<details>
<summary>Solution: <code>train.Dockerfile</code> and <code>.dockerignore</code></summary>

```dockerfile
FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv
ENV UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never UV_PROJECT_ENVIRONMENT=/opt/venv
WORKDIR /app

# Dependencies first: this layer is rebuilt only when the lock changes.
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev

COPY triage/ triage/
COPY pipeline/ pipeline/
COPY configs/ configs/
COPY train.py ./
ENTRYPOINT ["uv", "run", "--no-sync", "python", "train.py"]
```

```text
.venv/
data/
**/__pycache__/
```

`--frozen` installs exactly what `uv.lock` says and fails rather than re-resolving. `--no-sync` at run time uses the environment baked into the image instead of syncing again (which would need the network). The build itself downloads packages. In a real enclave, point uv at an internal mirror (`UV_INDEX_URL`) or build from a pre-filled cache.

</details>
