"""The quality gate: the last check before a candidate model version may be promoted.

    uv run python -m triage.gate latest --tolerance 0.02     # or: make check

The candidate (a run's model) and the @production model version are both evaluated on
the holdout set. The gate passes if the candidate is at least as good as production,
minus a tolerance for seed noise. The result is recorded on the candidate run, so
promotion can check that the gate was passed.
"""

import argparse
import sys

import mlflow

from triage.fit import evaluate
from triage.holdout import load_holdout
from triage.registry import production, resolve_run, setup


def quality_gate(candidate, production_model, x, y, tolerance):
    """Return (passed, candidate accuracy, production accuracy) on the holdout set x, y.

    Both models take uint8 images through triage.fit.evaluate(model, x, y), which returns an
    accuracy. The candidate passes if it is at most `tolerance` worse than production.
    """
    raise NotImplementedError("fill in quality_gate in triage/gate.py, see ../hands-on-2-automate.md step 2")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("run", nargs="?", default="latest", help="candidate run id, or 'latest'")
    parser.add_argument("--tolerance", type=float, default=0.02)
    parser.add_argument("--config", default="configs/train.yaml")
    args = parser.parse_args()

    cfg, client = setup(args.config)
    run_id = resolve_run(client, cfg, args.run)
    x, y, holdout_md5 = load_holdout()
    candidate = mlflow.pytorch.load_model(f"runs:/{run_id}/model")
    prod, prod_uri = production(client, cfg)

    print(f"holdout set: batch 11, {len(x)} images, md5 {holdout_md5}")
    print(f"candidate:   run {run_id} (data batches {client.get_run(run_id).data.tags.get('data.batches', '?')})")
    if prod is None:
        candidate_acc = evaluate(candidate, x, y)
        passed, production_acc = True, None
        print("production:  no model version is registered yet, so this candidate can become the first")
    else:
        print(f"production:  {prod_uri} (version {prod.version}, run {prod.run_id})")
        production_model = mlflow.pytorch.load_model(prod_uri)
        try:
            passed, candidate_acc, production_acc = quality_gate(candidate, production_model, x, y, args.tolerance)
        except NotImplementedError as err:
            print(f"QUALITY GATE: NOT WRITTEN YET ({err})")
            sys.exit(1)

    tags = {"gate.result": "passed" if passed else "failed", "gate.holdout_acc": f"{candidate_acc:.4f}",
            "gate.tolerance": str(args.tolerance), "data.holdout_md5": holdout_md5}
    if production_acc is not None:
        tags["gate.production_acc"] = f"{production_acc:.4f}"
    for key, value in tags.items():
        client.set_tag(run_id, key, value)

    line = f"holdout accuracy: candidate {candidate_acc:.4f}"
    if production_acc is not None:
        line += f"  production {production_acc:.4f}  tolerance {args.tolerance}"
    print(line)
    print("QUALITY GATE: PASSED" if passed else "QUALITY GATE: FAILED (production stays where it is)")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
