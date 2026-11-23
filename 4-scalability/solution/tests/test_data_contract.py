"""Stage 2 of `make check`: the data contract. Gold and the holdout set are what the model expects."""

import numpy as np
import pytest

from pipeline.common import CLASSES, HOLDOUT_BATCH, IMAGE_SHAPE
from triage.data import data_version, load_gold
from triage.holdout import load_holdout


@pytest.mark.parametrize("split", ["train", "val", "test"])
def test_gold_split_has_the_expected_shape(split):
    x, y = load_gold(split)
    assert x.dtype == np.uint8 and x.shape[1:] == IMAGE_SHAPE
    assert y.shape == (len(x),) and set(np.unique(y)) == set(range(len(CLASSES)))


def test_holdout_set_never_landed():
    assert HOLDOUT_BATCH not in data_version()["batches"]


def test_holdout_set_is_balanced_and_well_formed():
    x, y, _ = load_holdout()
    assert x.dtype == np.uint8 and x.shape[1:] == IMAGE_SHAPE and len(x) > 2000
    counts = np.bincount(y, minlength=len(CLASSES))
    assert counts.min() > 0.5 * counts.mean(), f"holdout class counts look skewed: {counts}"
