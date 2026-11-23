"""Labels arrive late: grade the predictions of a production window once its tiles are labelled.

    uv run python -m triage.labels 5        # or: make labels BATCH=5

The analysts have now checked the tiles of batch BATCH. The labels are matched to the service's
predictions through the window's receipt (request id -> tile), and the accuracy goes to
~/mlops-data/monitoring/latest.json, published as window_accuracy on /metrics.
"""

import argparse
import json

import numpy as np

from triage.data import CLASSES
from triage.window import REQUESTS, label_of, model_run, update_latest, windows


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("batch", type=int)
    args = parser.parse_args()

    source = f"batch {args.batch}"
    matching = [w for w in (json.loads(p.read_text()) for p in windows()) if w["source"] == source]
    if not matching:
        raise SystemExit(f"no production window has seen {source} yet: `make traffic BATCH={args.batch}` first")
    window = matching[-1]

    answers = {}
    with open(REQUESTS) as f:
        for line in f:
            r = json.loads(line)
            if r["id"] in window["receipt"]:
                answers[r["id"]] = r
    ids = sorted(answers)
    y = np.array([label_of(window["receipt"][i]) for i in ids])
    pred = np.array([answers[i]["predicted"] for i in ids])
    version = answers[ids[0]]["model_version"]
    accuracy = float((y == pred).mean())

    _, tags, metrics = model_run(version)
    print(f"labels for {source} arrived: {len(ids)} predictions in {window['window']} can now be graded\n")
    print(f"{'class':22s} {'true':>5s} {'predicted':>9s} {'recall':>7s}")
    for k, name in enumerate(CLASSES):
        n = int((y == k).sum())
        recall = (pred[y == k] == k).mean() if n else float("nan")
        print(f"{name:22s} {n:5d} {int((pred == k).sum()):9d} {recall:7.2f}")
    print(f"\naccuracy on {window['window']}: {accuracy:.3f}")
    print(f"model version {version}: test_acc {metrics.get('test_acc', float('nan')):.3f} at training time, "
          f"on batches {tags.get('data.batches')}")

    update_latest("labels", {"window": window["window"], "batch": args.batch, "accuracy": accuracy})
    print("published on http://localhost:8000/metrics: window_accuracy")


if __name__ == "__main__":
    main()
