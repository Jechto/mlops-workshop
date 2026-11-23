# Take-home: a dashboard, a second opinion, and closing the loop

Module 3 · optional · about 60–90 minutes on your VPS. Work in your `3-monitoring/start/` folder (or in `3-monitoring/solution/`), with `make mlflow` running in a second terminal and `make serve` started.

## Part 1: a dashboard (20 min)

In-room you typed Prometheus queries by hand. A dashboard keeps them in one place, one row per monitoring layer.

1. Add Grafana to `compose.yaml`:

   ```yaml
     grafana:
       image: grafana/grafana:13.3.1
       network_mode: host
       environment:
         GF_AUTH_ANONYMOUS_ENABLED: "true"
         GF_AUTH_ANONYMOUS_ORG_ROLE: Admin
         GF_ANALYTICS_REPORTING_ENABLED: "false"   # act as if air-gapped: no phoning home
         GF_ANALYTICS_CHECK_FOR_UPDATES: "false"
   ```

2. `make serve`, then open **http://localhost:3000**. Add a Prometheus data source with the URL `http://localhost:9090`.
3. Build a dashboard with four rows: **system** (`up`, `process_resident_memory_bytes`), **service** (request rate, p95 latency, error rate), **data** (`drift_ks_statistic` per feature), **model** (`drift_psi`, `window_mean_confidence`, `window_accuracy`).
4. Replay batch 4 and batch 5 again (`make traffic BATCH=4`, `make drift`, …) and watch the dashboard.

Which panel would you put at the top, the one people see first? Why?

Stretch: save the dashboard as JSON and provision it from a file, so a fresh `make serve` brings it back. Grafana calls this *provisioning*.

## Part 2: a second opinion with Evidently (25 min)

You hand-rolled KS and PSI. Evidently is an open-source library that computes many drift tests and writes an HTML report, all locally.

1. Write `drift_report.py` that
   - loads the reference features with `triage.drift.reference(version)` (cached in `~/mlops-data/monitoring/reference-v<version>.npz`);
   - computes the same six features for the images of a window (`triage.window.load_window`, `window_requests`, `window_images`, then `triage.drift.image_features`);
   - puts both into pandas DataFrames with the column names in `triage.drift.FEATURES`, plus a `predicted` column;
   - runs Evidently's data drift preset on them and saves the report as HTML.

   Evidently's API changes between versions: look up "DataDriftPreset" in the docs of the version in `uv.lock` (`uv tree --package evidently`).

2. Run it for the windows of batch 4 and batch 5. Open the HTML in Firefox. Does Evidently agree with your numbers? Which tests does it use by default, and which threshold?

3. Now the take-home batch. Batch 6 comes from a **new area of operations**, with mostly sea and forest:

   ```bash
   make traffic BATCH=6
   make drift
   python drift_report.py   # for the new window
   make labels BATCH=6
   ```

   Batch 6 is a **label shift**: the class mix changed, not what each class looks like. Yet the brightness and contrast features alarm too. Why? (Hint: what does a typical SeaLake tile look like?) And what happened to accuracy? Is this an alarm you would act on? Which rung of the action ladder?

## Part 3, stretch: close the loop (30 min)

1. **An alert rule.** Add a rule file to Prometheus that fires when `max(drift_ks_statistic) > 0.1`:

   ```yaml
   # monitoring/alerts.yml
   groups:
     - name: drift
       rules:
         - alert: InputDrift
           expr: max(drift_ks_statistic) > 0.1
           labels: {severity: investigate}
           annotations:
             summary: "Input drift: KS {{ $value }} on the latest window"
   ```

   Mount it into the Prometheus container, add `rule_files: [/etc/prometheus/alerts.yml]` to `monitoring/prometheus.yml`, and `make serve`. Then find the alert under *Alerts* at http://localhost:9090. (Sending the alert to someone needs Alertmanager, which is another container. What would its receiver be inside an enclave?)

2. **Retrain on the new data.** The labels for batch 5 have arrived, so it can land:

   ```bash
   make land BATCH=5
   make data
   make train
   ```

   Register the new run as a new version of `eurosat-triage`, then restart the service so it loads the latest version (`make stop && make serve`) and replay batch 5 again. Now `make drift`: what is the **reference data** now? Why is the drift smaller, and why does it still alarm? What does `make labels BATCH=5` say? Is that a fair test of the new model? (Module 4 answers this with a fixed holdout set.) If Module 4 already landed batch 7 on this VPS, it is in the new data version too, and registering by hand skips Module 4's quality gate: in `4-scalability/solution/`, `make retrain` does the train, gate and register in one go.

3. Open the new model version's run in MLflow. Can you see from its lineage alone that it was trained on the hazy batch?

## Extra stretch: write the service yourself

Delete `triage/serve.py` (it's in git) and write your own: load the registered model version from MLflow, accept an image, apply the **same** preprocessing as training, return the class, the confidence and the model version, and expose `/metrics`. Then compare it with ours. Which mistakes would have been silent?
