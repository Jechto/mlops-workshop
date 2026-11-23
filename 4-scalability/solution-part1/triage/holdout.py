"""The holdout set: batch 11, read straight from the inbox.

It never lands in bronze, so it never enters silver or gold, and it is the same for every
data version. That is what makes accuracies of model versions trained on different data
versions comparable. Decoding follows the silver rules (RGB, 64 x 64 x 3, unreadable files
skipped), so a model sees holdout images exactly as it sees gold images.
"""

import io
import json
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image

from pipeline.common import CLASSES, HOLDOUT_BATCH, IMAGE_SHAPE, INBOX, md5sum, read_manifest

CACHE = Path("data/holdout")


def _source():
    rows = [r for r in read_manifest(INBOX / "manifest.csv") if r["batch"] == HOLDOUT_BATCH]
    if not rows:
        raise SystemExit(f"holdout batch {HOLDOUT_BATCH} is missing from {INBOX / 'manifest.csv'}")
    row = rows[0]
    path = INBOX / row["file"]
    actual = md5sum(path)
    if actual != row["md5"]:
        raise SystemExit(f"holdout set {path} has md5 {actual}, the inbox manifest says {row['md5']}")
    return path, actual


def load_holdout():
    """Return (images uint8 N x 64 x 64 x 3, labels int64 N, md5 of the holdout batch zip)."""
    path, md5 = _source()
    meta = CACHE / "holdout.json"
    if meta.exists() and json.loads(meta.read_text()).get("md5") == md5:
        return np.load(CACHE / "x.npy"), np.load(CACHE / "y.npy"), md5

    images, labels = [], []
    with zipfile.ZipFile(path) as zf:
        for member in sorted(zf.namelist()):
            try:
                img = np.asarray(Image.open(io.BytesIO(zf.read(member))).convert("RGB"))
            except OSError:
                continue
            if img.shape == IMAGE_SHAPE:
                images.append(img)
                labels.append(CLASSES.index(member.split("/")[0]))

    x, y = np.stack(images), np.array(labels, dtype=np.int64)
    CACHE.mkdir(parents=True, exist_ok=True)
    np.save(CACHE / "x.npy", x)
    np.save(CACHE / "y.npy", y)
    meta.write_text(json.dumps({"batch": HOLDOUT_BATCH, "md5": md5, "n_images": len(x)}) + "\n")
    return x, y, md5
