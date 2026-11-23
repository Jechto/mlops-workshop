# Hands-on: monitoring the workshop project

Module 3 · in pairs · 09:40–10:30. Each of you works on your own VPS.

Your registered model version is now a **service**. Batches 4 and 5 have just arrived from the imagery provider. They don't land in bronze: they are **production traffic**, sent to the service without labels. You'll watch that service at all four **monitoring layers** and find out which signal notices first when something changes.

```
make traffic ──▶ /predict (FastAPI, your model version) ◀── Prometheus scrapes /metrics
                      │ logs                                     ▲
                      ▼                                          │ gauges
              production window ──────▶ make drift ──────────────┘
```

## 0. Start the service (5 min)

The MLflow server from yesterday has to be running, because the service loads its model version from it. If it isn't, start it in a **second terminal** and leave it running:

```bash
cd ~/mlops-workshop/3-monitoring/start && make mlflow
```

Then, in your first terminal:

```bash
cd ~/mlops-workshop/3-monitoring/start
make serve            # builds and starts the service and Prometheus (docker compose)
```

Open Firefox and type the full addresses:

- **http://localhost:8000/docs**: the service. Open `POST /predict` → *Try it out*, choose any `.jpg` from `~/mlops-workshop/3-monitoring/sample-tiles/` and *Execute*.
- **http://localhost:9090**: Prometheus. Under *Status → Target health*, the `eurosat-triage` target should be **UP**.

**Which model version** answered your request? Find its run in MLflow (http://localhost:5000): what was it trained on?

<details><summary>It doesn't start</summary>

- `make logs` shows the service's log.
- "no registered version of eurosat-triage": register a model version in MLflow (Module 2, hands-on 2, step 4).
- "permission denied … docker.sock": log out of ThinLinc and back in, so your user is in the `docker` group.
- To serve another version than the latest: `make serve MODEL_VERSION=1`.
</details>

## 1. System and service layers (15 min)

Prometheus already sees the **system** layer. Graph `process_resident_memory_bytes` and `up`. The **service** layer is still blind: nobody counts the requests.

Open `triage/serve.py` and find the three `TODO`s:

1. a **counter** `predict_requests_total` of answered requests, labelled with the predicted class;
2. a **histogram** `predict_latency_seconds` of how long each answer takes;
3. a **counter** `predict_errors_total` of rejected requests.

Save the file: the service restarts by itself (watch `make logs`). Check that the new metrics appear at http://localhost:8000/metrics, then replay batch 4, the clean one:

```bash
make traffic BATCH=4      # ~2,500 tiles, about 10-30 s
```

In Prometheus (*Query*, then the *Graph* tab), try:

```
sum(rate(predict_requests_total[1m]))
histogram_quantile(0.95, rate(predict_latency_seconds_bucket[1m]))
sum(rate(predict_errors_total[1m]))
sum by (predicted_class) (rate(predict_requests_total[1m]))
```

The traffic contains a few **malformed requests**, as real clients send. Do you see them? What would you have known about them without the error counter?

Stuck? `cd ../solution-part1 && make serve` has part 1 done: it replaces your service with the solved one. Your production windows are kept (they live in `~/mlops-data/monitoring/`), and you continue in `solution-part1/`.

## 2. Data and model layers, without labels (20 min)

The service layer will stay green for the rest of this exercise. To see whether the *model* is still right, compare what the service saw (the **production window**) with what the model version was trained on (its **reference data**, found through its lineage tag `data.batches`).

Fill the three gaps in `triage/drift.py`:

- **(a)** `image_features`: mean brightness and contrast (standard deviation) per colour channel, for each image;
- **(b)** `ks_test`: a two-sample Kolmogorov–Smirnov test per feature, reference vs. window;
- **(c)** `psi`: the population stability index of the predicted classes.

Then:

```bash
make drift                # compares the latest window (batch 4) with the reference data
```

Batch 4 should be quiet. Now the next delivery arrives:

```bash
make traffic BATCH=5
make drift
```

`make drift` also publishes its result on `/metrics`. Graph `drift_ks_statistic`, `drift_psi` and `window_mean_confidence` in Prometheus.

- Which features alarm? Which don't?
- Did the PSI cross 0.25 ("act")? Did the mean confidence move?
- Look at the service-layer graphs from part 1. Did anything there notice?

## 3. Labels arrive (10 min)

A week later, the analysts have checked the tiles. Their labels arrive:

```bash
make labels BATCH=4
make labels BATCH=5
```

You now get the actual **accuracy** of each window, and per class. Graph `window_accuracy`. How big was the drop? Which classes broke?

**Partner question:** which signal would have woken you first? Which one would you trust enough to page someone at night, and with what threshold?

Done early? Write down a threshold for every signal you saw and argue for it with your partner. Then look at the optional [take-home](take-home.md).

## Leave it running

Keep the service and Prometheus running until the end of the module. `make stop` stops both. Module 4 starts from the folder `4-scalability/start/`.
