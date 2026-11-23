"""Stage 3 of `make check`: smoke-train. One short training run end to end, and a sanity check of its output."""

import torch

from triage.config import load_config
from triage.data import load_gold, to_tensor
from triage.fit import fit, seed_everything


def test_smoke_train():
    cfg = load_config("configs/train.yaml", ["train.epochs=1", "threads=2"])
    seed_everything(cfg.seed, cfg.threads)
    x, y = load_gold("train")
    x_val, y_val = load_gold("val")
    model, val_acc = fit(cfg, x[:1024], y[:1024], x_val[:256], y_val[:256])

    model.eval()
    with torch.no_grad():
        probs = model(to_tensor(x_val[:16])).softmax(1)
    assert probs.shape == (16, 10)
    assert torch.isfinite(probs).all() and torch.allclose(probs.sum(1), torch.ones(16))
    assert 0.0 <= val_acc <= 1.0
