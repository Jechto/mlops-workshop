"""Step 4: the data check. Gold has the shape the model expects; record the data version."""

import hashlib
import json

import numpy as np

from pipeline.common import CLASSES, GOLD, IMAGE_SHAPE, manifest_md5, pipeline_version

SPLITS = ("train", "val", "test")


def gold_sha256():
    h = hashlib.sha256()
    for split in SPLITS:
        for part in ("x", "y"):
            h.update(np.load(GOLD / f"{split}_{part}.npy").tobytes())
        h.update((GOLD / f"{split}_ids.txt").read_bytes())
    return h.hexdigest()


def check(manifest_rows):
    seen = set()
    for split in SPLITS:
        x, y = np.load(GOLD / f"{split}_x.npy"), np.load(GOLD / f"{split}_y.npy")
        ids = set((GOLD / f"{split}_ids.txt").read_text().split())
        assert x.dtype == np.uint8 and x.shape[1:] == IMAGE_SHAPE, f"{split}: images are {x.dtype} {x.shape}"
        assert y.shape == (len(x),) and len(ids) == len(x), f"{split}: {len(x)} images, {len(y)} labels"
        assert y.min() >= 0 and y.max() < len(CLASSES), f"{split}: labels outside 0..{len(CLASSES) - 1}"
        assert len(np.unique(y)) == len(CLASSES), f"{split}: not every class is present"
        assert not ids & seen, f"{split}: overlaps another split"
        seen |= ids

    commit, dirty = pipeline_version()
    version = {
        "batches": [row["batch"] for row in sorted(manifest_rows, key=lambda r: r["batch"])],
        "batch_md5": {row["file"]: row["md5"] for row in manifest_rows},
        "bronze_manifest_md5": manifest_md5(manifest_rows),
        "pipeline_commit": commit,
        "pipeline_dirty": dirty,
        "gold_sha256": gold_sha256(),
        "n_images": len(seen),
    }
    (GOLD / "data_version.json").write_text(json.dumps(version, indent=2) + "\n")
    print(f"check: gold ok, {len(seen)} images from batches {version['batches']}")
    print(f"data version: batches {version['batches']} + pipeline {commit[:7]}{' (dirty)' if dirty else ''}")
    print(f"gold sha256:  {version['gold_sha256']}")
