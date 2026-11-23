"""Hyperparameter optimisation with Optuna: several workers, 1 thread each, one shared study.

    make hpo                        # 4 workers until the study has 16 trials
    make hpo WORKERS=2 TRIALS=8
    make optuna-dashboard           # watch it at http://localhost:8080

Every trial is a short training run (2 epochs on the current gold layer) and is logged as an
MLflow run in the experiment "eurosat-triage-hpo", with the same lineage tags as `make train`.
Optuna calls the experiment a *study* and a run a *trial*: that is this tool's vocabulary.
"""

import argparse
import os
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

import mlflow
import optuna

from triage.config import flatten, load_config
from triage.data import load_gold, to_tensor
from triage.fit import fit, seed_everything
from triage.lineage import collect
from triage.registry import ensure_experiment

STUDY = "eurosat-triage-hpo"
MLOPS_DATA = Path(os.environ.get("MLOPS_DATA", "~/mlops-data")).expanduser()
STORAGE = os.environ.get("OPTUNA_STORAGE", f"sqlite:///{MLOPS_DATA}/optuna/optuna.db")
TRIAL_OVERRIDES = ["train.epochs=2", "threads=1", f"mlflow.experiment={STUDY}"]


def objective(trial, cfg, data):
    """Train one configuration chosen by Optuna and return the score Optuna should maximise."""
    x_train, y_train, x_val, y_val = data

    # GAP (a): let Optuna choose the configuration. Set cfg.train.lr (1e-4 to 1e-2, log scale),
    # cfg.train.weight_decay (1e-6 to 1e-2, log scale), cfg.model.width (16 to 64, step 16) and
    # cfg.model.dropout (0 to 0.5) with trial.suggest_float / trial.suggest_int.
    raise NotImplementedError("GAP (a) in hpo.py: suggest a configuration")
    # END GAP (a)

    seed_everything(cfg.seed, cfg.threads)

    # GAP (c): log the trial as an MLflow run, with lineage, like `make train` does.
    # Right now the trial trains, but nothing is logged.
    model, val_acc = fit(cfg, x_train, y_train, x_val, y_val)
    # END GAP (c)

    # GAP (b): tell Optuna how good this configuration was.
    raise NotImplementedError("GAP (b) in hpo.py: return the score Optuna should maximise")
    # END GAP (b)


def worker(args):
    cfg_overrides = TRIAL_OVERRIDES + args.overrides
    data = (*load_gold("train"), *load_gold("val"))
    mlflow.set_tracking_uri(load_config(args.config).mlflow.tracking_uri)
    mlflow.set_experiment(STUDY)
    study = optuna.load_study(study_name=STUDY, storage=STORAGE,
                              sampler=optuna.samplers.TPESampler(seed=args.worker_id))
    # Count finished and in-flight trials, not failed ones: a crash while filling the gaps
    # shouldn't use up the budget, and counting running trials stops all workers on time.
    counted = (optuna.trial.TrialState.COMPLETE, optuna.trial.TrialState.PRUNED, optuna.trial.TrialState.RUNNING)
    stop = optuna.study.MaxTrialsCallback(args.trials, states=counted)
    study.optimize(lambda t: objective(t, load_config(args.config, cfg_overrides), data), callbacks=[stop])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--trials", type=int, default=16, help="stop when the study has this many trials")
    parser.add_argument("--config", default="configs/train.yaml")
    parser.add_argument("--worker-id", type=int, default=None, help=argparse.SUPPRESS)
    parser.add_argument("overrides", nargs="*", help="extra section.key=value for every trial")
    args = parser.parse_args()

    if args.worker_id is not None:
        return worker(args)

    if args.workers > 4:
        sys.exit("at most 4 workers: each peaks at about 1 GB of RAM, and the VPS has no swap")
    if STORAGE.startswith("sqlite:///"):
        Path(STORAGE.removeprefix("sqlite:///")).parent.mkdir(parents=True, exist_ok=True)
    optuna.create_study(study_name=STUDY, storage=STORAGE, direction="maximize", load_if_exists=True)
    ensure_experiment(load_config(args.config).mlflow.tracking_uri, STUDY)
    print(f"study {STUDY!r} in {STORAGE}: {args.workers} workers until it has {args.trials} trials", flush=True)

    common = ["--trials", str(args.trials), "--config", args.config, *args.overrides]
    procs = [subprocess.Popen([sys.executable, __file__, "--worker-id", str(i), *common])
             for i in range(args.workers)]
    codes = [p.wait() for p in procs]

    study = optuna.load_study(study_name=STUDY, storage=STORAGE)
    best = study.best_trial
    print(f"\nbest trial {best.number}: val_acc {best.value:.4f}  {best.params}")
    sys.exit(max(codes))


if __name__ == "__main__":
    main()
