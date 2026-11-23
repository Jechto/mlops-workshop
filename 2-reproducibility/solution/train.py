"""Train the satellite-imagery triage model on the gold layer and log the run to MLflow.

    uv run python train.py                      # or: make train
    uv run python train.py train.lr=0.01        # override any config value
    uv run python train.py --config my.yaml
"""

import argparse
import random
import time
from dataclasses import asdict

import mlflow
import numpy as np
import torch
import torch.nn.functional as F

from triage.config import flatten, load_config
from triage.data import load_gold, to_tensor
from triage.lineage import collect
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

    mlflow.set_tracking_uri(cfg.mlflow.tracking_uri)
    mlflow.set_experiment(cfg.mlflow.experiment)
    with mlflow.start_run() as run:
        mlflow.log_params(flatten(cfg))
        mlflow.set_tags(collect())
        mlflow.log_dict(asdict(cfg), "config/train.yaml")  # the effective config, overrides included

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
            mlflow.log_metrics({"train_loss": loss.item(), "val_acc": val_acc}, step=epoch)
            print(f"epoch {epoch}  loss {loss.item():.3f}  val_acc {val_acc:.4f}  {time.time() - start:.0f}s", flush=True)

        test_acc = evaluate(model, x_test, y_test)
        mlflow.log_metrics({"test_acc": test_acc, "train_seconds": time.time() - start})
        mlflow.pytorch.log_model(model, name="model", input_example=to_tensor(x_val[:4]).numpy())
        print(f"test_acc {test_acc:.4f}")
        print(f"run {run.info.run_id} logged to {cfg.mlflow.tracking_uri}")


if __name__ == "__main__":
    main()
