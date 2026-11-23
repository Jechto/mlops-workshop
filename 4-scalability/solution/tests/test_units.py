"""Stage 1 of `make check`: unit tests. Fast, no data, no MLflow."""

import numpy as np
import torch

from triage.config import flatten, load_config
from triage.data import to_tensor
from triage.fit import augment
from triage.model import Net


def test_overrides_win_over_the_file():
    cfg = load_config("configs/train.yaml", ["train.lr=0.01", "model.width=16"])
    assert cfg.train.lr == 0.01 and cfg.model.width == 16


def test_flatten_gives_dotted_keys():
    assert "train.lr" in flatten(load_config("configs/train.yaml"))


def test_to_tensor_is_nchw_in_unit_range():
    x = to_tensor(np.full((2, 64, 64, 3), 255, dtype=np.uint8))
    assert x.shape == (2, 3, 64, 64) and float(x.max()) == 1.0


def test_model_outputs_one_score_per_class():
    assert Net(width=16)(torch.rand(4, 3, 64, 64)).shape == (4, 10)


def test_augment_keeps_shape_and_range():
    xb = torch.rand(8, 3, 64, 64)
    out = augment(xb.clone())
    assert out.shape == xb.shape and 0 <= float(out.min()) and float(out.max()) <= 1
