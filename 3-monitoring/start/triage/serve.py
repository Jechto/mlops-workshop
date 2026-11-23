"""The prediction service: a registered model version behind an HTTP API, with /metrics.

    make serve     # in Docker, together with Prometheus (see compose.yaml)
    uv run uvicorn triage.serve:app --port 8000     # or directly, without Docker

POST an image tile to /predict and get the class, the confidence and the model version back.
Every answered request is logged to ~/mlops-data/monitoring/ (the production window); Prometheus
scrapes /metrics.

Environment: MLFLOW_TRACKING_URI (default: the training config's), MODEL_NAME (eurosat-triage),
MODEL_VERSION (a number, or 'latest').
"""

import json
import os
import threading
import time
import uuid
from contextlib import asynccontextmanager

import mlflow
import torch
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import Response
from prometheus_client import CONTENT_TYPE_LATEST, REGISTRY, Counter, Histogram, generate_latest  # noqa: F401
from prometheus_client.core import GaugeMetricFamily

from triage.data import CLASSES, to_tensor
from triage.window import IMAGES, LATEST, MODEL_NAME, REQUESTS, decode, tracking_uri

# --- service layer metrics ---------------------------------------------------------------------
# TODO 1: a Counter "predict_requests_total" of answered requests, with the label "predicted_class".
# TODO 2: a Histogram "predict_latency_seconds" of the time it takes to answer a request.
#         Our answers take milliseconds, so pass buckets=(0.001, 0.0025, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0).
# TODO 3: a Counter "predict_errors_total" of rejected requests, with the label "reason".
# The prometheus_client docs: https://prometheus.github.io/client_python/instrumenting/


# --- data and model layer metrics: published from latest.json, written by `make drift`/`labels`
class LatestResults:
    def collect(self):
        latest = json.loads(LATEST.read_text()) if LATEST.exists() else {}
        drift, labels = latest.get("drift"), latest.get("labels")
        if drift:
            ks = GaugeMetricFamily("drift_ks_statistic", "KS statistic per image feature, latest window", labels=["feature"])
            for feature, v in drift["ks"].items():
                ks.add_metric([feature], v["statistic"])
            yield ks
            yield GaugeMetricFamily("drift_psi", "PSI of the predicted classes, latest window", value=drift["psi"])
            yield GaugeMetricFamily("window_mean_confidence", "Mean confidence, latest window", value=drift["mean_confidence"])
        if labels:
            yield GaugeMetricFamily("window_accuracy", "Accuracy on the latest labelled window", value=labels["accuracy"])


REGISTRY.register(LatestResults())

state = {}
log_lock = threading.Lock()


def load_model():
    client = mlflow.MlflowClient(tracking_uri())
    version = os.environ.get("MODEL_VERSION", "latest")
    if version == "latest":
        versions = client.search_model_versions(f"name='{MODEL_NAME}'")
        if not versions:
            raise SystemExit(f"no registered version of {MODEL_NAME} in MLflow at {tracking_uri()}: "
                             "train a model and register it (Module 2, hands-on 2)")
        version = str(max(int(v.version) for v in versions))
    mlflow.set_tracking_uri(tracking_uri())
    model = mlflow.pytorch.load_model(f"models:/{MODEL_NAME}/{version}")
    return model, version, client.get_model_version(MODEL_NAME, version).run_id


@asynccontextmanager
async def lifespan(app):
    torch.set_num_threads(1)
    state["model"], state["version"], state["run_id"] = load_model()
    IMAGES.mkdir(parents=True, exist_ok=True)
    print(f"serving {MODEL_NAME} version {state['version']} (run {state['run_id']})", flush=True)
    yield


app = FastAPI(title="EuroSAT triage", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL_NAME, "model_version": state["version"]}


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    start = time.perf_counter()
    data = file.file.read()
    try:
        img = decode(data)
    except ValueError as err:
        # TODO 3: count the rejected request, with reason="bad_image".
        raise HTTPException(status_code=400, detail=str(err))

    with torch.no_grad():
        probs = state["model"](to_tensor(img[None])).softmax(1)[0]
    k = int(probs.argmax())
    answer = {
        "id": uuid.uuid4().hex[:12],
        "class": CLASSES[k],
        "confidence": round(float(probs[k]), 4),
        "model_version": state["version"],
    }

    # The production window: what the service saw and what it answered.
    (IMAGES / f"{answer['id']}.jpg").write_bytes(data)
    line = {"time": time.time(), "id": answer["id"], "model_version": state["version"],
            "predicted": k, "confidence": answer["confidence"]}
    with log_lock, open(REQUESTS, "a") as f:
        f.write(json.dumps(line) + "\n")

    # TODO 1: count the answered request, labelled with the predicted class (CLASSES[k]).
    # TODO 2: observe the time since `start` in the latency histogram.
    return answer


@app.get("/metrics")
def metrics():
    return Response(generate_latest(REGISTRY), media_type=CONTENT_TYPE_LATEST)
