"""Small helpers around the MLflow model registry: find the candidate, load production, promote.

    uv run python -m triage.registry promote latest     # or a run id; used by `make retrain`
    uv run python -m triage.registry status             # which version is @production
"""

import argparse

import mlflow
from mlflow import MlflowClient
from mlflow.exceptions import MlflowException

from triage.config import load_config

ALIAS = "production"


def setup(config="configs/train.yaml"):
    cfg = load_config(config)
    mlflow.set_tracking_uri(cfg.mlflow.tracking_uri)
    return cfg, MlflowClient()


def ensure_experiment(tracking_uri, name):
    """Create the MLflow experiment once, before parallel runs start.

    If several processes call mlflow.set_experiment(name) for a new experiment at the same
    time, they race to create it, and some runs can end up in the "Default" experiment.
    """
    client = MlflowClient(tracking_uri)
    if client.get_experiment_by_name(name) is None:
        client.create_experiment(name)


def resolve_run(client, cfg, run):
    """'latest' means the newest finished run in the training experiment (what `make train` logs to)."""
    if run != "latest":
        return run
    exp = client.get_experiment_by_name(cfg.mlflow.experiment)
    runs = exp and client.search_runs(
        [exp.experiment_id], "attributes.status = 'FINISHED'", order_by=["attributes.start_time DESC"], max_results=1)
    if not runs:
        raise SystemExit(f"no finished run in experiment {cfg.mlflow.experiment!r}; run `make train` first")
    return runs[0].info.run_id


def production(client, cfg):
    """The model version to beat: @production, or else the latest registered version, or else None.

    Returns (model version, uri) so the caller can say which one it compares against.
    """
    name = cfg.mlflow.registered_model
    try:
        return client.get_model_version_by_alias(name, ALIAS), f"models:/{name}@{ALIAS}"
    except MlflowException:
        pass
    try:
        versions = client.search_model_versions(f"name = '{name}'")
    except MlflowException:
        versions = []
    if not versions:
        return None, None
    latest = max(versions, key=lambda v: int(v.version))
    return latest, f"models:/{name}/{latest.version}"


def promote(client, cfg, run_id):
    """Register the run's model and move @production to it. Only a run that passed the gate is promoted."""
    run = client.get_run(run_id)
    if run.data.tags.get("gate.result") != "passed":
        raise SystemExit(f"run {run_id} has not passed the quality gate (gate.result = "
                         f"{run.data.tags.get('gate.result', 'missing')}); not promoting")
    mv = mlflow.register_model(f"runs:/{run_id}/model", cfg.mlflow.registered_model)
    client.set_registered_model_alias(cfg.mlflow.registered_model, ALIAS, mv.version)
    for key in ("gate.holdout_acc", "gate.production_acc", "data.holdout_md5"):
        if key in run.data.tags:
            client.set_model_version_tag(cfg.mlflow.registered_model, mv.version, key, run.data.tags[key])
    print(f"promoted: {cfg.mlflow.registered_model} version {mv.version} (run {run_id}) is now @{ALIAS}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["promote", "status"])
    parser.add_argument("run", nargs="?", default="latest")
    parser.add_argument("--config", default="configs/train.yaml")
    args = parser.parse_args()
    cfg, client = setup(args.config)
    if args.command == "promote":
        promote(client, cfg, resolve_run(client, cfg, args.run))
    else:
        mv, uri = production(client, cfg)
        print(f"production: {uri} = version {mv.version} (run {mv.run_id})" if mv else "production: nothing registered yet")


if __name__ == "__main__":
    main()
