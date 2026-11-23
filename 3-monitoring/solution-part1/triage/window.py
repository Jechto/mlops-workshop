"""Production windows: what the service saw, and the reference data to compare it with.

The service appends one line per answered request to ~/mlops-data/monitoring/requests.jsonl and keeps
the image in ~/mlops-data/monitoring/images/. `make traffic` records the start and end time of each
replay as a window in ~/mlops-data/monitoring/windows/. A window is everything the service answered in
that time span, whatever batch it came from.
"""

import io
import json
import os
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

from pipeline.common import BRONZE, CLASSES, IMAGE_SHAPE, INBOX, read_manifest

# Shared by every project folder: `make` sets MONITORING=~/mlops-data/monitoring; in the container it
# is mounted at data/monitoring.
MONITORING = Path(os.environ.get("MONITORING", "data/monitoring")).expanduser()
REQUESTS = MONITORING / "requests.jsonl"
IMAGES = MONITORING / "images"
WINDOWS = MONITORING / "windows"
LATEST = MONITORING / "latest.json"  # what /metrics publishes: the latest drift and label results

MODEL_NAME = os.environ.get("MODEL_NAME", "eurosat-triage")


def tracking_uri():
    """MLflow server: MLFLOW_TRACKING_URI if set, else the one in the training config."""
    if "MLFLOW_TRACKING_URI" in os.environ:
        return os.environ["MLFLOW_TRACKING_URI"]
    from triage.config import load_config

    return load_config(os.environ.get("CONFIG", "configs/train.yaml")).mlflow.tracking_uri


def decode(data):
    """JPEG bytes -> uint8 64 x 64 x 3, with the silver layer's rules. Raises ValueError."""
    try:
        img = np.asarray(Image.open(io.BytesIO(data)).convert("RGB"))
    except OSError as err:
        raise ValueError(f"not a readable image: {err}") from None
    if img.shape != IMAGE_SHAPE:
        raise ValueError(f"wrong shape {img.shape}, expected {IMAGE_SHAPE}")
    return img


# --- batches -----------------------------------------------------------------------------------

def batch_zip(batch):
    """A batch is read from bronze if it has landed, else from the inbox (it is still 'in flight')."""
    for where in (BRONZE, INBOX):
        for row in read_manifest(where / "manifest.csv"):
            if row["batch"] == batch:
                return where / row["file"]
    raise SystemExit(f"batch {batch} is neither in {BRONZE} nor in {INBOX}")


def read_batch(batch):
    """[(member, jpeg bytes)] for one batch, members like 'Forest/Forest_12.jpg'."""
    with zipfile.ZipFile(batch_zip(batch)) as zf:
        return [(m, zf.read(m)) for m in sorted(zf.namelist()) if not m.endswith("/")]


def label_of(member):
    return CLASSES.index(member.split("/")[0])


# --- windows -----------------------------------------------------------------------------------

def windows():
    return sorted(WINDOWS.glob("window-*.json"))


def load_window(name=None):
    """The named window (e.g. 'window-002'), or the latest one."""
    paths = windows()
    if not paths:
        raise SystemExit("no production window yet: replay some traffic first, e.g. `make traffic BATCH=4`")
    if name:
        path = WINDOWS / f"{name.removesuffix('.json')}.json"
        if not path.exists():
            raise SystemExit(f"no window {name}; have {[p.stem for p in paths]}")
    else:
        path = paths[-1]
    return json.loads(path.read_text())


def window_requests(window):
    """The service's log lines for the requests answered inside the window's time span."""
    rows = []
    with open(REQUESTS) as f:
        for line in f:
            r = json.loads(line)
            if window["started"] <= r["time"] <= window["ended"]:
                rows.append(r)
    return rows


def window_images(rows):
    return np.stack([decode((IMAGES / f"{r['id']}.jpg").read_bytes()) for r in rows])


# --- reference data ----------------------------------------------------------------------------

def model_run(version):
    """(run_id, run tags, run metrics) of a registered model version."""
    import mlflow

    client = mlflow.MlflowClient(tracking_uri())
    run_id = client.get_model_version(MODEL_NAME, str(version)).run_id
    run = client.get_run(run_id)
    return run_id, run.data.tags, run.data.metrics


def reference_images(version):
    """The training data of a model version, found through its lineage tag data.batches."""
    _, tags, _ = model_run(version)
    batches = [int(b) for b in tags["data.batches"].split(",")]
    images = []
    for b in batches:
        for _, data in read_batch(b):
            try:
                images.append(decode(data))
            except ValueError:  # the silver layer rejected these too
                pass
    return batches, np.stack(images)


def update_latest(section, values):
    """Merge one section ('drift' or 'labels') into latest.json, which the service publishes."""
    latest = json.loads(LATEST.read_text()) if LATEST.exists() else {}
    latest[section] = values
    LATEST.write_text(json.dumps(latest, indent=2))
