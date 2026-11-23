"""The training loop, shared by train.py, hpo.py and the smoke test, so all three train the same way."""

import random
import time

import numpy as np
import torch
import torch.nn.functional as F

from triage.data import to_tensor
from triage.model import Net

# Memory, not speed, is the limit on a VPS: images are converted to float one batch at a time.
EVAL_BATCH = 128


def pixel_stats(x, chunk=512):
    """Per-channel mean and std of uint8 images (N x H x W x 3), scaled to [0, 1], without a float copy of x."""
    total, total_sq, n = np.zeros(3), np.zeros(3), 0
    for i in range(0, len(x), chunk):
        part = x[i:i + chunk].reshape(-1, 3).astype(np.float64) / 255
        total += part.sum(0)
        total_sq += (part ** 2).sum(0)
        n += len(part)
    mean = total / n
    return mean, np.sqrt(total_sq / n - mean ** 2)


def seed_everything(seed, threads):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.set_num_threads(threads)
    torch.use_deterministic_algorithms(True)


def evaluate(model, x, y):
    """Accuracy of `model` on uint8 images `x` and integer labels `y`.

    Works for a Net being trained and for a model loaded from MLflow. A loaded model is an
    exported graph whose train/eval mode was fixed when it was logged, so only a Net is switched.
    """
    switch = isinstance(model, Net) and model.training
    if switch:
        model.eval()
    correct = 0
    with torch.no_grad():
        for i in range(0, len(x), EVAL_BATCH):
            xb, yb = to_tensor(x[i:i + EVAL_BATCH]), torch.from_numpy(y[i:i + EVAL_BATCH])
            correct += (model(xb).argmax(1) == yb).sum().item()
    if switch:
        model.train()
    return correct / len(x)


def augment(xb):
    """Random horizontal flips. xb is a float batch, N x 3 x H x W."""
    flip = torch.rand(len(xb)) < 0.5
    xb[flip] = xb[flip].flip(3)
    return xb


def fit(cfg, x_train, y_train, x_val, y_val, on_epoch=None):
    """Train a Net with `cfg` and return (model in eval mode, final validation accuracy).

    on_epoch(epoch, train_loss, val_acc) is called after every epoch, for logging or pruning.
    """
    model = Net(cfg.model.width, cfg.model.dropout)
    model.set_normalization(*pixel_stats(x_train))
    opt = torch.optim.Adam(model.parameters(), lr=cfg.train.lr, weight_decay=cfg.train.weight_decay)
    yt = torch.from_numpy(y_train)

    start = time.time()
    val_acc = 0.0
    for epoch in range(1, cfg.train.epochs + 1):
        perm = torch.randperm(len(yt))
        for i in range(0, len(yt), cfg.train.batch_size):
            idx = perm[i:i + cfg.train.batch_size]
            loss = F.cross_entropy(model(augment(to_tensor(x_train[idx.numpy()]))), yt[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
        val_acc = evaluate(model, x_val, y_val)
        print(f"epoch {epoch}  loss {loss.item():.3f}  val_acc {val_acc:.4f}  {time.time() - start:.0f}s", flush=True)
        if on_epoch:
            on_epoch(epoch, loss.item(), val_acc)
    model.eval()  # hand back an inference-ready model: MLflow exports it in this mode
    return model, val_acc
