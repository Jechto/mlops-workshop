"""Drift: compare a production window with the model version's reference data. No labels needed.

    uv run python -m triage.drift                    # or: make drift  (the latest window)
    uv run python -m triage.drift --window window-001

Data layer:  per-image features (brightness and contrast per colour channel), KS test per feature.
Model layer: PSI of the predicted-class distribution, and the mean confidence.
The result goes to ~/mlops-data/monitoring/latest.json, which the service publishes on /metrics.
"""

import argparse

import numpy as np
from scipy import stats  # noqa: F401  (for gap b)

from triage.window import (
    MODEL_NAME, MONITORING, load_window, reference_images, tracking_uri, update_latest,
    window_images, window_requests,
)

FEATURES = ["brightness_r", "brightness_g", "brightness_b", "contrast_r", "contrast_g", "contrast_b"]
KS_ALARM = 0.1    # alarm when the largest gap between the two cumulative curves is above this
PSI_ALARM = 0.25  # rule of thumb: < 0.1 stable, 0.1-0.25 watch, > 0.25 act


def image_features(images):
    """uint8 N x 64 x 64 x 3 -> float N x 6: mean brightness and contrast (std) per channel, in [0, 1]."""
    # TODO (a): scale to [0, 1], then return the per-channel mean (brightness) and the per-channel
    #   standard deviation (contrast) of each image, as one N x 6 array in the order of FEATURES.
    #   Hint: images have shape N x 64 x 64 x 3, so take .mean() and .std() over axis=(1, 2).
    raise NotImplementedError("gap (a) in triage/drift.py: image_features")


def ks_test(reference, current):
    """Two-sample KS test per feature column: [(statistic, p-value), ...]."""
    # TODO (b): for each feature column j, run scipy's two-sample KS test (stats.ks_2samp) on
    #   reference[:, j] and current[:, j], and return a list of (statistic, p-value) tuples.
    raise NotImplementedError("gap (b) in triage/drift.py: ks_test")


def psi(reference_classes, current_classes, n_classes=10, eps=1e-4):
    """Population stability index between two lists of predicted class indices."""
    # TODO (c): q = the share of each class in reference_classes, p = the same for current_classes
    #   (np.bincount(..., minlength=n_classes) / len(...)). Clip both to at least eps, so an
    #   empty class does not divide by zero, then return sum((p - q) * ln(p / q)) as a float.
    raise NotImplementedError("gap (c) in triage/drift.py: psi")


def reference(version):
    """Features, predicted classes and confidences on the reference data (cached per model version)."""
    cache = MONITORING / f"reference-v{version}.npz"
    if cache.exists():
        ref = np.load(cache)
        return [int(b) for b in ref["batches"]], ref["features"], ref["predicted"], ref["confidence"]

    import mlflow
    import torch

    from triage.data import to_tensor

    batches, images = reference_images(version)
    mlflow.set_tracking_uri(tracking_uri())
    model = mlflow.pytorch.load_model(f"models:/{MODEL_NAME}/{version}")
    with torch.no_grad():
        probs = torch.cat([model(to_tensor(images[i:i + 512])).softmax(1) for i in range(0, len(images), 512)])
    conf, pred = probs.max(1)
    np.savez(cache, batches=batches, features=image_features(images), predicted=pred.numpy(), confidence=conf.numpy())
    return reference(version)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--window", help="e.g. window-001 (default: the latest)")
    args = parser.parse_args()

    window = load_window(args.window)
    rows = window_requests(window)
    versions = sorted({r["model_version"] for r in rows})
    if len(versions) != 1:
        raise SystemExit(f"{window['window']} was answered by model versions {versions}; compare one at a time")
    version = versions[0]

    batches, ref_features, ref_pred, ref_conf = reference(version)
    cur_features = image_features(window_images(rows))
    cur_pred = np.array([r["predicted"] for r in rows])
    cur_conf = np.array([r["confidence"] for r in rows])

    print(f"{window['window']}: {len(rows)} requests, model version {version}")
    print(f"reference data: batches {batches} ({len(ref_features)} images), found through the run's lineage\n")
    print(f"{'feature':14s} {'reference':>9s} {'window':>8s} {'KS':>6s} {'p':>9s}")
    ks = {}
    for name, (stat, p), r, c in zip(FEATURES, ks_test(ref_features, cur_features), ref_features.T, cur_features.T):
        ks[name] = {"statistic": float(stat), "p": float(p)}
        flag = "  ALARM" if stat > KS_ALARM else ""
        print(f"{name:14s} {r.mean():9.3f} {c.mean():8.3f} {stat:6.3f} {p:9.2g}{flag}")

    score = psi(ref_pred, cur_pred)
    print(f"\nPSI of predicted classes: {score:.3f}{'  ALARM' if score > PSI_ALARM else ''}")
    print(f"mean confidence: reference {ref_conf.mean():.3f}, window {cur_conf.mean():.3f}")

    update_latest("drift", {
        "window": window["window"], "model_version": version, "ks": ks, "psi": score,
        "mean_confidence": float(cur_conf.mean()), "reference_mean_confidence": float(ref_conf.mean()),
    })
    print("\npublished on http://localhost:8000/metrics: drift_ks_statistic, drift_psi, window_mean_confidence")


if __name__ == "__main__":
    main()
