"""Step 3: silver -> gold. A deterministic train/val/test split the model trains on."""

import numpy as np

from pipeline.common import GOLD, SILVER

SPLIT_SEED = 1234
TEST_FRACTION = 0.1
VAL_FRACTION = 0.1


def build():
    images = np.load(SILVER / "images.npy")
    labels = np.load(SILVER / "labels.npy")
    ids = (SILVER / "ids.txt").read_text().split()

    # TODO (c): make the split deterministic. Silver comes in whatever order the file system
    # gives, and the permutation below is unseeded, so gold changes on every run. Sort first
    # (order = np.argsort(ids, kind="stable")), then shuffle that order with a generator
    # seeded by SPLIT_SEED (np.random.default_rng(SPLIT_SEED).permutation(...)).
    order = np.argsort(ids, kind="stable")
    order = order[np.random.default_rng(SPLIT_SEED).permutation(len(order))]

    n_test = int(len(order) * TEST_FRACTION)
    n_val = int(len(order) * VAL_FRACTION)
    splits = {"test": order[:n_test], "val": order[n_test:n_test + n_val], "train": order[n_test + n_val:]}

    GOLD.mkdir(parents=True, exist_ok=True)
    for split, idx in splits.items():
        np.save(GOLD / f"{split}_x.npy", images[idx])
        np.save(GOLD / f"{split}_y.npy", labels[idx])
        (GOLD / f"{split}_ids.txt").write_text("\n".join(ids[i] for i in idx) + "\n")
    print("gold: " + ", ".join(f"{s} {len(i)}" for s, i in splits.items()))
