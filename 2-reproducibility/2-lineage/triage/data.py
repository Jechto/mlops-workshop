"""Load the gold layer that `make data` produced."""

import json
from pathlib import Path

import numpy as np
import torch

from pipeline.common import CLASSES  # noqa: F401  (re-exported for the service and friends)

GOLD = Path("data/gold")


def load_gold(split, gold_dir=GOLD):
    """Return (images uint8 N x 64 x 64 x 3, labels int64 N) for 'train', 'val' or 'test'."""
    gold_dir = Path(gold_dir)
    if not (gold_dir / f"{split}_x.npy").exists():
        raise SystemExit(f"no gold data in {gold_dir}; run `make data` first")
    return np.load(gold_dir / f"{split}_x.npy"), np.load(gold_dir / f"{split}_y.npy")


def data_version(gold_dir=GOLD):
    return json.loads((Path(gold_dir) / "data_version.json").read_text())


def to_tensor(images):
    """uint8 N x H x W x 3 -> float N x 3 x H x W in [0, 1]."""
    return torch.from_numpy(np.ascontiguousarray(images)).permute(0, 3, 1, 2).float().div(255)
