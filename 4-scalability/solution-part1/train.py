"""Train the satellite-imagery triage model on the gold layer and log the run to MLflow.

    uv run python train.py                      # or: make train
    uv run python train.py train.lr=0.01        # override any config value
    uv run python train.py --config my.yaml
"""

import argparse
import time
from dataclasses import asdict

import mlflow

from triage.config import flatten, load_config
from triage.data import load_gold, to_tensor
from triage.fit import evaluate, fit, seed_everything
from triage.lineage import collect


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

    mlflow.set_tracking_uri(cfg.mlflow.tracking_uri)
    mlflow.set_experiment(cfg.mlflow.experiment)
    with mlflow.start_run() as run:
        mlflow.log_params(flatten(cfg))
        mlflow.set_tags(collect())
        mlflow.log_dict(asdict(cfg), "config/train.yaml")  # the effective config, overrides included

        start = time.time()
        model, _ = fit(cfg, x_train, y_train, x_val, y_val,
                       on_epoch=lambda epoch, loss, val_acc: mlflow.log_metrics(
                           {"train_loss": loss, "val_acc": val_acc}, step=epoch))

        test_acc = evaluate(model, x_test, y_test)
        mlflow.log_metrics({"test_acc": test_acc, "train_seconds": time.time() - start})
        mlflow.pytorch.log_model(model, name="model", input_example=to_tensor(x_val[:4]).numpy())
        print(f"test_acc {test_acc:.4f}")
        print(f"run {run.info.run_id} logged to {cfg.mlflow.tracking_uri}")


if __name__ == "__main__":
    main()
