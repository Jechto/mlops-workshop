"""Train the satellite-imagery triage model on the gold layer.

    uv run python train.py                      # or: make train
    uv run python train.py train.lr=0.01        # override any config value
    uv run python train.py --config my.yaml
"""

import argparse
import random
import time
from dataclasses import asdict  # noqa: F401  (for TODO 2)

import numpy as np
import torch
import torch.nn.functional as F

from triage.config import flatten, load_config  # noqa: F401  (flatten is for TODO 2)
from triage.data import load_gold, to_tensor
from triage.model import Net


def seed_everything(seed, threads):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.set_num_threads(threads)
    torch.use_deterministic_algorithms(True)


def evaluate(model, x, y):
    model.eval()
    correct = 0
    with torch.no_grad():
        for i in range(0, len(x), 512):
            correct += (model(to_tensor(x[i:i + 512])).argmax(1) == torch.from_numpy(y[i:i + 512])).sum().item()
    model.train()
    return correct / len(x)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", default="configs/train.yaml")
    parser.add_argument("overrides", nargs="*", help="section.key=value")
    args = parser.parse_args()
    cfg = load_config(args.config, args.overrides)
    seed_everything(cfg.seed, cfg.threads)

    x_train, y_train = load_gold("train")
    x_val, y_val = load_gold("val")
    x_test, y_test = load_gold("test")

    model = Net(cfg.model.width, cfg.model.dropout)
    pixels = x_train.reshape(-1, 3) / 255
    model.set_normalization(pixels.mean(0), pixels.std(0))
    opt = torch.optim.Adam(model.parameters(), lr=cfg.train.lr, weight_decay=cfg.train.weight_decay)
    xt, yt = to_tensor(x_train), torch.from_numpy(y_train)

    # TODO 1: log this run to MLflow (http://localhost:5000; start the server with `make mlflow`).
    #   import mlflow, then point it at cfg.mlflow.tracking_uri and cfg.mlflow.experiment, and wrap
    #   the training below in `with mlflow.start_run() as run:`.
    # TODO 2: log every config value as a param (flatten(cfg) gives {"train.lr": 0.002, ...}),
    #   and the effective config (overrides included) as an artifact:
    #   mlflow.log_dict(asdict(cfg), "config/train.yaml")
    # TODO 3: set the lineage tags: `from triage.lineage import collect` and mlflow.set_tags(collect()).
    #   Look at what collect() returns: which term of the equation does each tag pin down?
    start = time.time()
    for epoch in range(1, cfg.train.epochs + 1):
        perm = torch.randperm(len(xt))
        for i in range(0, len(xt), cfg.train.batch_size):
            idx = perm[i:i + cfg.train.batch_size]
            xb = xt[idx]
            flip = torch.rand(len(idx)) < 0.5
            xb[flip] = xb[flip].flip(3)
            loss = F.cross_entropy(model(xb), yt[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
        val_acc = evaluate(model, x_val, y_val)
        # TODO 4: log train_loss and val_acc as metrics, with step=epoch.
        print(f"epoch {epoch}  loss {loss.item():.3f}  val_acc {val_acc:.4f}  {time.time() - start:.0f}s", flush=True)

    test_acc = evaluate(model, x_test, y_test)
    # TODO 5: log test_acc, and log the model itself:
    #   mlflow.pytorch.log_model(model, name="model", input_example=to_tensor(x_val[:4]).numpy())
    print(f"test_acc {test_acc:.4f}")


if __name__ == "__main__":
    main()
