---
theme: default
title: "Module 3: Monitoring"
author: Nicki Skafte Detlefsen
info: MLOps Workshop, 25–26 November 2026, DTU Lyngby
colorSchema: light
aspectRatio: 16/9
canvasWidth: 980
transition: fade
fonts:
  sans: Inter
  mono: JetBrains Mono
layout: default
class: px-12 py-9
---

<div class="kicker">MLOps Workshop · Day 2 · More</div>

# Module 3: Monitoring

<p class="lede">How do we know whether an ML system is still working?</p>

<div class="flex justify-center mt-6"><img src="/img/title-data-drift.png" alt="A feature drifting between two years" style="max-height: 250px; max-width: 80%" /></div>

<div class="footline">Build something better before building more.</div>

<!--
Day 2 opens here. Yesterday was Better (understand, reproduce). Today is More: more users, more data, more change. Before we scale anything, we need to be able to see it.
VPSs: everyone should be logged in by 09:40. Co-teacher checks that `docker compose` works on a few machines during lecture 1.
-->

---
class: px-12 py-9
---

<div class="kicker">Module 3 · This morning</div>

# Observe before we scale

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div>

| | |
|---|---|
| 09:00 | **Lecture:** system health vs. model health |
| 09:40 | **Hands-on:** monitoring the workshop project |
| 10:30 | *Break* |
| 10:45 | **Group exercise:** designing monitoring |
| 11:30 | **Lecture and discussion:** from signal to action |

</div>
<div>

#### The goal of this module

<div class="mt-2">Know <b>what to watch</b> on a running ML system, <b>what you can't see yet</b>, and <b>what to do</b> when something moves.</div>

<div class="callout mt-5">The system can be green while the model is wrong.</div>

<div class="small mt-5">Yesterday: <b>Better</b>. Understand → Reproduce.<br>Today: <b>More</b>. <b>Observe</b> → Scale → Automate.</div>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Module 3 · Where we are</div>

# Yesterday the model stayed on the laptop

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-center">
<div>

At the end of Module 2 we had a **registered model version** with full **lineage**: code, data version, configuration and environment.

<div class="mt-4">Nobody has used it yet. Today it leaves the laptop:</div>

<ol class="steps mt-3">
<li><b>Package → Deploy:</b> the model version becomes a service</li>
<li><b>Monitor:</b> we watch it while the world changes</li>
<li><b>Feedback → Data:</b> what we see goes back into the next model version</li>
</ol>

</div>
<div class="flex justify-center"><LifecycleRing :size="330" :highlight="['Package', 'Deploy', 'Monitor', 'Feedback']" center="EuroSAT triage" /></div>
</div>

<!--
No other module covers Package→Deploy, so we bridge it in 8 minutes and then spend the morning on Monitor→Feedback.
-->

---
layout: center
class: text-center
---

<div class="kicker">09:00–09:40 · Lecture 1</div>

# System health vs. model health

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The deployment bridge</div>

# A model version becomes a service

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-5">
<div>

A model file does nothing on its own. Something has to:

<ol class="steps mt-3">
<li><b>Load</b> the model version, once, at start-up</li>
<li><b>Accept</b> inputs in an agreed format (an image tile)</li>
<li><b>Predict</b>, with the <i>same</i> preprocessing as in training</li>
<li><b>Return</b> an answer someone can act on</li>
</ol>

<div class="callout mt-4">An <b>API</b> does this conversion. A <b>container</b> carries the API, the model and the environment as one unit.</div>

</div>
<div>

```python
app = FastAPI()
model, version = load_registered_model("eurosat")

@app.post("/predict")
async def predict(file: UploadFile):
    img = Image.open(file.file).convert("RGB")
    x = eval_transform(img).unsqueeze(0)
    probs = model(x).softmax(1)[0]
    k = int(probs.argmax())
    return {"class": CLASSES[k],
            "confidence": float(probs[k]),
            "model_version": version}
```

<div class="small mt-2">The service you get at 09:40 is this, plus monitoring.</div>

</div>
</div>

<div class="footline">[1] Skafte Detlefsen, <i>Machine Learning Operations</i> (DTU 02476), day 8.</div>

<!--
From DTU day 8. Point at step 3: training/serving skew is one of the most common silent failures. Reuse the code that defines the eval transform; never re-implement it in the service.
model_version in the response: every prediction can be traced back to a model version, and from there through lineage to the data. That is Module 2 paying off.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The deployment bridge</div>

# Three ways to deploy a model

<div class="grid grid-cols-3 gap-7 mt-6">
<div class="col">
<span class="tag">Batch</span>
<h4>Score a pile, on a schedule</h4>
<p class="text-sm">Every night, classify every tile that arrived today. High throughput, latency in hours. The simplest thing to monitor.</p>
</div>
<div class="col">
<span class="tag solid">Request-response</span>
<h4>One answer per call</h4>
<p class="text-sm">An analyst tool sends a tile and waits for the class. Latency in milliseconds. This is what we run today.</p>
</div>
<div class="col">
<span class="tag">Edge</span>
<h4>On the device</h4>
<p class="text-sm">The model runs on the platform that collects the data, without a connection. Updates and monitoring data travel rarely.</p>
</div>
</div>

<div class="callout mt-7"><b>In an air gap</b> no deployment type changes the basic rule: monitoring data stays where the predictions are made. You have to bring the dashboards to the data, not the data to a SaaS dashboard.</div>

<!--
Stream processing exists too (continuous output, LLM chat), but it is not needed here.
Shadow and canary deployments come in lecture 3, as safe ways to *act* on what monitoring tells us.
Ask the room: which of these is closest to how your models reach users?
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The four monitoring layers</div>

# What do we watch?

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-5 items-center">
<div class="flex justify-center"><MonitoringLayers detail :width="500" /></div>
<div>

Every running ML system can be watched at four <b>monitoring layers</b>. Each answers a different question.

<div class="mt-4">The bottom two are ordinary software monitoring. The top two are what ML adds.</div>

<div class="mt-4">Above them sits the <b>outcome</b>: is the mission better off? Important, rarely measurable by the ML team. We name it and leave it.</div>

<div class="callout mt-5">We will come back to this figure all morning.</div>

</div>
</div>

<!--
This is the module's backbone. Walk it bottom-up: a failure at a lower layer usually shows up at every layer above it (machine dies → no answers → no predictions). The reverse is not true: the model can be badly wrong while everything below is green.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Green system, wrong model</div>

# Software fails loudly. ML fails silently.

<div class="grid grid-cols-2 gap-10 mt-6">
<div class="col">
<h4>Monday, 08:00</h4>
<div class="dash mt-2">
<div><span class="dot ok"></span>CPU 35%</div>
<div><span class="dot ok"></span>2 400 requests / hour</div>
<div><span class="dot ok"></span>0 errors</div>
<div><span class="dot ok"></span>p95 latency 40 ms</div>
</div>
<p class="text-sm mt-3">Every dashboard is green.</p>
</div>
<div v-click class="col">
<h4>Same Monday, what actually happened</h4>
<p class="text-sm">The imagery provider recalibrated its sensor on Friday. Tiles are slightly brighter. The model now calls far more tiles "Industrial", with high confidence.</p>
<p class="text-sm mt-3">No exception. No error code. <b>Every answer is a valid, confident, wrong answer.</b></p>
</div>
</div>

<div v-click class="callout mt-6">Remember the failure-mode card <b>"New sensor, same model"</b>? Nobody noticed for six weeks. At 09:40 you will build the alarm that would have caught it.</div>

<style>
.dash { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
.dash > div { background: #fff; border: 1px solid var(--line); padding: 0.4rem 0.6rem; font-size: 0.85rem; }
.dot { display: inline-block; width: 0.6rem; height: 0.6rem; border-radius: 50%; margin-right: 0.45rem; }
.dot.ok { background: #2e8b57; }
</style>

<!--
Callback to card 2 from yesterday's game. This is the core message of the module: the system can be green while the model is wrong.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · What can fail?</div>

# Three kinds of failure

<div class="grid grid-cols-3 gap-7 mt-6">
<div class="col">
<span class="tag">Software</span>
<h4>The service breaks</h4>
<p class="text-sm">A dependency update, a full disk, a malformed request that crashes the handler, a container that never restarted.</p>
<p class="small mt-2">Layers: system, service</p>
</div>
<div class="col">
<span class="tag solid">ML</span>
<h4>The model is wrong</h4>
<p class="text-sm">The inputs drift, an edge case was never in training, the preprocessing in serving differs from training, a feedback loop builds up.</p>
<p class="small mt-2">Layers: data, model</p>
</div>
<div class="col">
<span class="tag">Outcome</span>
<h4>Nobody is better off</h4>
<p class="text-sm">The model is right, but analysts don't trust it, the classes don't match what they need, or it shifts work instead of saving it.</p>
<p class="small mt-2">Layer: outcome</p>
</div>
</div>

<div class="callout mt-7"><b>30 seconds with your neighbour:</b> for the satellite triage model, name one of each that could happen <i>this week</i>.</div>

<div class="footline">[1] Skafte Detlefsen, <i>Machine Learning Operations</i> (DTU 02476), day 11.</div>

<!--
DTU day 11's software / ML / business split, with "business" renamed outcome. Take 2–3 answers from the room, one per column. If the outcome column is hard: "analysts start double-checking every Industrial tile, so the model saves no time".
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Monitoring without ground truth</div>

# The answer arrives late, or never

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-6">
<div>

To know whether a prediction was **right**, you need its label. In production, labels come late:

<ul class="mt-3">
<li>an analyst looks at the tile next week,</li>
<li>a field report comes back next month,</li>
<li>or nobody ever checks most tiles.</li>
</ul>

<div class="mt-4">That delay is the <b>label lag</b>. Until the label arrives, you can only watch <b>proxies</b>: the inputs and the predictions themselves.</div>

</div>
<div>

<div class="lag">
<div class="lag-row"><span class="lab">Prediction</span><span class="bar now"></span></div>
<div class="lag-row"><span class="lab">Proxies</span><span class="bar proxy"></span></div>
<div class="lag-row"><span class="lab">Labels</span><span class="bar gap"></span><span class="bar label"></span></div>
<div class="lag-axis"><span>t = 0</span><span>label lag</span><span>accuracy known</span></div>
</div>

<div class="callout mt-6">Most of the time, you are monitoring a model you can't grade yet.</div>

</div>
</div>

<style>
.lag { display: flex; flex-direction: column; gap: 8px; font-size: 0.78rem; }
.lag-row { display: flex; align-items: center; height: 22px; }
.lab { width: 5.5rem; color: var(--muted); }
.bar { height: 14px; border-radius: 2px; }
.now { width: 6px; background: var(--dtu); }
.proxy { flex: 1; background: #e7c4c4; }
.gap { flex: 0.62; border-bottom: 2px dashed var(--line); height: 7px; border-radius: 0; margin-bottom: 7px; }
.label { flex: 0.38; background: var(--dtu); }
.lag-axis { display: flex; justify-content: space-between; padding-left: 5.5rem; color: var(--muted); font-size: 0.68rem; border-top: 1px solid var(--line); padding-top: 3px; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Exercise · 3 minutes</div>

# The natural label lag

<div class="callout mt-8" style="font-size: 1.05rem">
A model predicts whether a vehicle in a fleet will need a major repair <b>within the next 12 months</b>, so parts can be ordered in time.
</div>

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>1 · When does the label arrive?</h4>
<p>When do you find out whether a given prediction was right?</p>
</div>
<div class="col">
<h4>2 · What do you watch until then?</h4>
<p>How could you know the model is failing <b>before</b> the labels arrive?</p>
</div>
</div>

<!--
Pairs, 3 minutes, then 3–4 answers. DTU's version used a 5-year loan; this one is a neutral example.
Answer to 1: after 12 months at the earliest, and "no repair" is only certain at the very end. Positive labels trickle in earlier than negative ones: the labels themselves are biased in time.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Exercise · Our take</div>

# Watch what you can see, while you wait

<div class="grid grid-cols-2 gap-x-10 gap-y-5 mt-6">
<div class="col">
<h4>Input drift</h4>
<p class="text-sm">Has the fleet changed? New vehicle types, longer routes, a colder region. The inputs no longer look like the training data.</p>
</div>
<div class="col">
<h4>Prediction drift</h4>
<p class="text-sm">The model suddenly predicts twice as many repairs as last quarter. Either the world changed, or the pipeline broke.</p>
</div>
<div class="col">
<h4>Leading indicators</h4>
<p class="text-sm">Early signals correlated with the label: warning lights, minor repairs, parts ordered. Partial labels, but early.</p>
</div>
<div class="col">
<h4>External context</h4>
<p class="text-sm">A known change in how the fleet is used. A human knows about it before any metric moves.</p>
</div>
</div>

<div class="callout mt-6">For the satellite model the same four exist: <b>tile statistics</b>, <b>class mix</b>, <b>analyst corrections</b>, and <b>"we changed provider"</b>.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Cold start</div>

# A new model version starts blind

<div class="grid grid-cols-2 gap-10 mt-6">
<div class="col">
<span class="tag">Phase 1</span>
<h4>Zero ground truth</h4>
<p class="mb-2">The first days or weeks after deployment.</p>
<ul class="text-sm">
<li>Input data quality: missing, corrupt or malformed inputs</li>
<li>Input distribution vs. <b>reference data</b></li>
<li>Output distribution: class mix, confidence</li>
</ul>
</div>
<div class="col">
<span class="tag solid">Phase 2</span>
<h4>Labels arrive</h4>
<p class="mb-2">Some predictions get checked.</p>
<ul class="text-sm">
<li>Actual accuracy on a production window</li>
<li>Per-class errors: which classes broke?</li>
<li>Concept shift: inputs look the same, answers changed</li>
</ul>
</div>
</div>

<div class="callout mt-7">The <b>reference data</b> is the model version's own training data, and you find it through <b>lineage</b>. Without Module 2 there is nothing to compare against.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Drift</div>

# Three ways the world moves

<table class="drift mt-5">
<thead><tr><th></th><th>What changes</th><th>What stays</th><th>Satellite triage example</th></tr></thead>
<tbody>
<tr><td><b>Covariate shift</b></td><td>the inputs <i>P(x)</i></td><td>the rule <i>P(y | x)</i></td><td>A <b>new sensor</b>, or <b>haze</b> over the area. Tiles look different; a forest is still a forest.</td></tr>
<tr><td><b>Label shift</b></td><td>the class mix <i>P(y)</i></td><td>what each class looks like <i>P(x | y)</i></td><td>A <b>new area of operations</b>: mostly sea and forest, almost no residential areas.</td></tr>
<tr><td><b>Concept shift</b></td><td>the rule <i>P(y | x)</i></td><td>often the inputs</td><td>The analysts start calling solar farms <b>"Industrial"</b> instead of "Pasture". Same pixels, new right answer.</td></tr>
</tbody>
</table>

<div class="callout mt-5">All three are <b>drift</b>. Covariate and label shift are visible without labels. Concept shift is only visible once labels arrive.</div>

<div class="footline">[1] Skafte Detlefsen, <i>Machine Learning Operations</i> (DTU 02476), day 11.<br>[2] Huyen, <i>Designing Machine Learning Systems</i>, 2022, ch. 8.</div>

<style>
.drift { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
.drift th { text-align: left; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); border-bottom: 2px solid var(--ink); padding: 0.3rem 0.5rem; }
.drift td { border-bottom: 1px solid var(--line); padding: 0.5rem; vertical-align: top; }
</style>

<!--
DTU day 11 table, with EuroSAT examples instead of the healthcare ones. In the hands-on, batch 5 is the haze (covariate shift) and the take-home batch 6 is the new area of operations (label shift).
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Detecting drift</div>

# Compare a production window with reference data

<div class="grid grid-cols-2 gap-10 mt-5">
<div class="col">
<span class="tag">Inputs · numbers</span>
<h4>Kolmogorov–Smirnov (KS) test</h4>
<p class="text-sm">Compute a feature per image, for example mean brightness. Compare the two distributions: the KS statistic is the largest gap between their cumulative curves (0 = identical, 1 = no overlap).</p>
<div class="small mt-3">With thousands of images every tiny change is "significant". Alarm on the <b>size</b> of the gap, not only the p-value.</div>
</div>
<div class="col">
<span class="tag">Predictions · categories</span>
<h4>Population stability index (PSI)</h4>
<p class="text-sm">Compare the share of each predicted class:</p>

$$\mathrm{PSI} = \sum_{k} (p_k - q_k)\,\ln\frac{p_k}{q_k}$$

<div class="small">Rule of thumb: below 0.1 stable, 0.1–0.25 watch, above 0.25 act.</div>
</div>
</div>

<div class="callout mt-5">A <b>production window</b> is a span of what the service saw, compared <i>as a whole</i>. One odd tile is not drift.</div>

<div class="footline">[3] Rabanser et al., <i>Failing Loudly</i>, 2019.</div>

<!--
p = share of class k in the window, q = share in the reference data. Add a small epsilon so empty classes don't divide by zero (that is one of the gaps in drift.py).
Mention: Evidently, alibi-detect, NannyML implement these and more; the take-home compares Evidently's numbers with yours.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Several modalities</div>

# One pipeline, one drift signal per modality

<div class="mt-5">

| Modality | Cheap input signal to compare | A typical silent failure |
|---|---|---|
| **Images** | Mean brightness, contrast, size, sensor id | A new camera or haze: valid pixels, different world |
| **Audio** | Level, sample rate, codec, share of silence | A new recording system: same words, worse transcripts |
| **Text and OCR** | Language mix, length, OCR confidence, unknown-character rate | Poorer scans: the extractor still answers, with garbage |
| **Tabular and network** | Feature ranges, missing values, new categories | A firmware update renames a field: zeros everywhere |

</div>

<div class="callout mt-5">When modalities are combined, one stream can degrade while the others hide it. Monitor <b>each stream before it is combined</b>, and the combined output after.</div>

<!--
Same KS and PSI as on the last slide; only the feature you compute changes. Ask: "which of your inputs would you notice last if it broke?" The scenario cards after the break have one system per modality, so this is the bridge to the design exercise.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Logs, metrics, traces</div>

# Three kinds of signal

<div class="grid grid-cols-3 gap-7 mt-6">
<div class="col">
<h4>Logs</h4>
<p class="text-sm">One record per event: "request 4f2 from tool X, predicted Forest, 0.93". Detail for debugging and audit. Heavy.</p>
</div>
<div class="col">
<h4>Metrics</h4>
<p class="text-sm">Numbers aggregated over time: requests per second, p95 latency, drift score. Cheap, the basis for dashboards and alerts.</p>
</div>
<div class="col">
<h4>Traces</h4>
<p class="text-sm">One request's path through several services, with timings. Matters once the model is one step among many.</p>
</div>
</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-8 mt-7 items-center">
<div class="callout"><b>Prometheus</b> is one implementation of "metrics": the service exposes its numbers at <code>/metrics</code>, and Prometheus <b>pulls</b> them every few seconds and stores them as time series. Open source, runs inside the enclave.</div>
<div class="small">Other implementations of the same capability: InfluxDB, VictoriaMetrics, OpenTelemetry collectors, a cloud vendor's monitoring service.</div>
</div>

<div class="footline">[4] Prometheus documentation, prometheus.io/docs.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Metrics in practice</div>

# Three metric types are enough

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-5">
<div>

<ol class="steps">
<li><b>Counter:</b> only goes up. Requests, errors, predictions per class. You look at its <b>rate</b>.</li>
<li><b>Gauge:</b> goes up and down. Memory in use, the latest drift score, mean confidence.</li>
<li><b>Histogram:</b> counts values in buckets. Latency. You ask for a <b>quantile</b>.</li>
</ol>

</div>
<div>

```python
from prometheus_client import Counter, Histogram

REQUESTS = Counter("predict_requests_total",
                   "Requests to /predict",
                   ["predicted_class"])
LATENCY = Histogram("predict_latency_seconds",
                    "Time spent in /predict")
```

```text
sum(rate(predict_requests_total[1m]))
histogram_quantile(0.95,
  rate(predict_latency_seconds_bucket[1m]))
```

</div>
</div>

<div class="small mt-4">You will type these two queries in 15 minutes.</div>

<div class="footline">[4] Prometheus documentation, prometheus.io/docs.</div>

---
layout: center
class: text-center
---

<div class="kicker">09:40–10:30 · Hands-on</div>

# Monitoring the workshop project

---
class: px-12 py-9
---

<div class="kicker">Hands-on · What you get</div>

# A running service, waiting to be watched

<div class="arch mt-6">
<div class="box">make traffic<br><span>replays a batch, no labels</span></div>
<div class="arr">→</div>
<div class="box main">/predict<br><span>FastAPI · registered model version</span></div>
<div class="arr">←</div>
<div class="box">Prometheus<br><span>scrapes /metrics</span></div>
<div></div><div></div>
<div class="arr">↓ logs</div>
<div></div>
<div class="arr">↑ via /metrics</div>
<div></div><div></div>
<div class="box">production window<br><span>what the service saw</span></div>
<div class="arr">→</div>
<div class="box">make drift<br><span>KS + PSI vs. reference data</span></div>
</div>

<div class="grid grid-cols-3 gap-6 mt-6 text-sm">
<div><b>Starts in</b> the folder <code>3-monitoring/start</code>: yesterday's project + the service + Prometheus in Compose.</div>
<div><b>Batch 4</b> has just arrived from the provider. It's clean. <b>Batch 5</b> arrives next.</div>
<div><b>No labels</b> come with the batches. They arrive "later", with <code>make labels</code>.</div>
</div>

<style>
.arch { display: grid; grid-template-columns: 1fr 2.2rem 1.3fr 2.2rem 1fr; row-gap: 4px; align-items: center; }
.arch .box { border: 1.5px solid #cfc8c0; background: #fff; padding: 0.55rem; text-align: center; font-weight: 600; font-size: 0.88rem; border-radius: 3px; }
.arch .box span { display: block; font-weight: 400; font-size: 0.7rem; color: var(--muted); }
.arch .box.main { border-color: var(--dtu); background: #f6eded; }
.arch .arr { text-align: center; color: var(--muted); font-size: 1.1rem; }
.arch .arr { font-size: 0.8rem; }
</style>

<!--
The batches are the same bronze stream as yesterday: batches 1–3 are what the model was trained on. 4 and 5 have NOT landed in bronze: they are production traffic the model sees, not training data. Make that distinction explicit: a batch is a delivery; a production window is what the service saw.
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on · 0 · Start · 5 min</div>

# Start the service

```bash
cd ~/mlops-workshop/3-monitoring/start
make mlflow                          # in a second terminal, if it isn't running
make serve                           # docker compose: the service and Prometheus
```

<div class="grid grid-cols-2 gap-8 mt-6">
<div class="col">
<h4>The service</h4>
<p>Type <b><code>http://localhost:8000/docs</code></b> into Firefox. <code>POST /predict</code> → "Try it out" with a tile from <code>3-monitoring/sample-tiles/</code>.</p>
</div>
<div class="col">
<h4>Prometheus</h4>
<p>Type <b><code>http://localhost:9090</code></b>. Under Status → Target health, the service should be <b>UP</b>.</p>
</div>
</div>

<div class="callout mt-6">Which <b>model version</b> answered your request? Can you find its run in MLflow?</div>

<!--
If `make serve` fails, `make logs` shows why. Almost always: "no registered version of eurosat-triage" (register one in MLflow, Module 2 hands-on 2 step 4), MLflow not running (`make mlflow`), or "permission denied" on the Docker socket (log out of ThinLinc and back in).
The Forest sample tile comes back as "Pasture": a free teaching moment. The file name says Forest; the service has no way to know.
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on · 1 · System and service layers · 15 min</div>

# Make the service measurable

<div class="grid grid-cols-[1fr_1fr] gap-8 mt-4">
<div>

In `triage/serve.py`, find the three `TODO`s:

<ol class="steps mt-2">
<li>a <b>counter</b> of requests, labelled by predicted class</li>
<li>a <b>histogram</b> of latency</li>
<li>a <b>counter</b> of errors (bad input → HTTP 400)</li>
</ol>

<div class="mt-4">Save: the service reloads by itself. Then replay batch 4:</div>

```bash
make traffic BATCH=4
```

<div class="small mt-2">The system layer is already there: graph <code>process_resident_memory_bytes</code> and <code>up</code>.</div>

</div>
<div>

#### In Prometheus, graph

```text
sum(rate(predict_requests_total[1m]))
```
```text
histogram_quantile(0.95,
  rate(predict_latency_seconds_bucket[1m]))
```
```text
sum(rate(predict_errors_total[1m]))
```

<div class="callout mt-4">The traffic contains a few <b>malformed requests</b>. Do they show up? What would have happened without the error counter?</div>

</div>
</div>

<div class="small mt-3">Stuck? <code>cd ../solution-part1 && make serve</code> has this part done. Full instructions: <code>3-monitoring/hands-on.md</code>.</div>

---
class: px-12 py-9
---

<div class="kicker">Hands-on · 2 · Data and model layers · 20 min</div>

# Watch the inputs and the predictions, without labels

<div class="grid grid-cols-[1.05fr_1fr] gap-8 mt-4">
<div>

Fill the three gaps in `triage/drift.py`:

<ol class="steps mt-2">
<li><b>features:</b> mean brightness and contrast (std) per colour channel, per image</li>
<li><b>KS test</b> per feature: production window vs. reference data</li>
<li><b>PSI</b> on the predicted-class distribution</li>
</ol>

<div class="small mt-3">The reference data is found through the model version's lineage. <code>drift.py</code> already does that for you.</div>

</div>
<div>

```bash
make drift              # window from batch 4
make traffic BATCH=5    # the next delivery
make drift              # window from batch 5
```

<div class="mt-3"><code>make drift</code> pushes its result to the service, so Prometheus has it too:</div>

```text
drift_ks_statistic
drift_psi
window_mean_confidence
```

</div>
</div>

<div class="callout mt-4">Batch 4 should stay <b>quiet</b>. What happens with batch 5?</div>

<!--
Drift runs offline on the logged production window, not per request. This is the realistic pattern: windows of hundreds or thousands of inputs, compared as a whole.
VS Code AI extension is fine as a fallback for the gaps. The point is reading the numbers, not writing numpy.
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on · 3 · Labels arrive · 10 min</div>

# A week later, the analysts have checked the tiles

```bash
make labels BATCH=4
make labels BATCH=5
```

<div class="grid grid-cols-2 gap-8 mt-6">
<div class="col">
<h4>What you get</h4>
<p>The actual accuracy of the predictions in each production window, and the per-class errors. Now you can grade the model.</p>
</div>
<div class="col">
<h4>Partner question</h4>
<p><b>Which signal would have woken you first?</b> Which one would you trust enough to page someone at night?</p>
</div>
</div>

<div class="small mt-6">Done early? Write down a threshold for each signal and argue for it. Then look at <code>3-monitoring/take-home.md</code>.</div>

---
class: px-12 py-9
---

<div class="kicker">Hands-on · Debrief</div>

# What the four layers saw

<table class="drift mt-5">
<thead><tr><th>Layer</th><th>Signal</th><th>Batch 4 (clean)</th><th>Batch 5 (haze)</th><th>Needs labels?</th></tr></thead>
<tbody>
<tr><td>System</td><td>up, memory</td><td>fine</td><td>fine</td><td>no</td></tr>
<tr><td>Service</td><td>requests, errors, p95 latency</td><td>fine (~20 ms)</td><td>fine (~20 ms)</td><td>no</td></tr>
<tr><td>Data</td><td>KS on brightness</td><td>≤ 0.03</td><td><b>0.17–0.26: alarm</b></td><td>no</td></tr>
<tr><td>Data</td><td>KS on contrast</td><td>≤ 0.03</td><td>0.03–0.07</td><td>no</td></tr>
<tr><td>Model</td><td>PSI on predicted classes</td><td>0.00</td><td>0.14 (watch)</td><td>no</td></tr>
<tr><td>Model</td><td>mean confidence</td><td>0.70</td><td>0.61</td><td>no</td></tr>
<tr><td>Model</td><td>accuracy on the window</td><td>71%</td><td><b>60%</b></td><td><b>yes</b>, a week late</td></tr>
</tbody>
</table>

<div class="callout mt-6">The service layer never noticed. The data layer noticed first, without a single label.</div>

<style>
.drift { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
.drift th { text-align: left; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); border-bottom: 2px solid var(--ink); padding: 0.3rem 0.5rem; }
.drift td { border-bottom: 1px solid var(--line); padding: 0.5rem; vertical-align: top; }
</style>

<!--
Expected values for the newest version after Module 2's roll-back (the default config on batches 1-3). A VPS that skipped the roll-back serves the detective's changed version: other PSI and accuracy numbers; KS depends only on the reference data. Ask two pairs for their numbers. Full table: 3-monitoring/README.md.
The subtlety: brightness alarms, contrast barely moves, and PSI only says "watch". Without the data layer, nobody would have been woken.
-->

---
layout: center
class: text-center
---

<div class="kicker">10:30–10:45</div>

# Break

---
layout: center
class: text-center
---

<div class="kicker">10:45–11:30 · Group exercise</div>

# Designing monitoring

---
class: px-12 py-9
---

<div class="kicker">Group exercise · The scenarios</div>

# Pick one system per table

<div class="grid grid-cols-2 gap-x-8 gap-y-5 mt-5">
<div class="col">
<span class="tag">A</span>
<h4>Aerial image triage</h4>
<p class="text-sm">Flags vehicles and new structures in drone imagery for an analyst queue. Thousands of frames per sortie.</p>
</div>
<div class="col">
<span class="tag">B</span>
<h4>Document routing</h4>
<p class="text-sm">Classifies incoming documents in several languages by topic and sends each to the right analyst team.</p>
</div>
<div class="col">
<span class="tag">C</span>
<h4>Network anomaly detection</h4>
<p class="text-sm">Scores network flows inside an internal network and raises the unusual ones for a security analyst.</p>
</div>
<div class="col">
<span class="tag">D</span>
<h4>Speech transcription</h4>
<p class="text-sm">Transcribes recorded radio and phone audio to searchable text, in two languages.</p>
</div>
</div>

<div class="small mt-4">The full cards, with the details you need, are in <code>3-monitoring/scenario-cards.md</code>. Try to spread out: at least two tables per scenario.</div>

---
class: px-12 py-9
---

<div class="kicker">Group exercise · The monitoring canvas</div>

# For each layer, fill one row

<table class="drift mt-4 canvas">
<thead><tr><th>Layer</th><th>Signal</th><th>Reference</th><th>Threshold</th><th>Who is alerted</th><th>Action</th></tr></thead>
<tbody>
<tr><td class="muted">Outcome</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Model</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Data</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Service</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>System</td><td></td><td></td><td></td><td></td><td></td></tr>
</tbody>
</table>

<div class="grid grid-cols-2 gap-8 mt-5">
<div class="callout"><b>Label lag:</b> what can't you see, and for how long? Write it at the bottom of the canvas.</div>
<div class="callout"><b>Constraint:</b> monitoring data cannot leave the enclave. Where does it live, and who may look at it?</div>
</div>

<div class="small mt-4">Printed A3 canvas on every table; the template is <code>3-monitoring/monitoring-canvas.md</code>.</div>

<style>
.drift { width: 100%; border-collapse: collapse; font-size: 0.82rem; }
.drift th { text-align: left; font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); border-bottom: 2px solid var(--ink); padding: 0.3rem 0.5rem; }
.drift td { border-bottom: 1px solid var(--line); padding: 0.5rem; vertical-align: top; }
.canvas td { height: 1.5rem; }
.canvas td:first-child { font-weight: 600; width: 5.5rem; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Group exercise · How we run it</div>

# 45 minutes

<ol class="steps mt-6">
<li><b>25 min · Design.</b> Fill the canvas for your scenario. Be concrete: "drift" is not a signal, "mean audio level per hour vs. last month's training set" is.</li>
<li><b>15 min · Gallery walk.</b> Canvases go on the wall. Walk to a table with the <i>same</i> scenario and one with a <i>different</i> one. Leave one sticky note on each: a signal they missed, or a threshold you doubt.</li>
<li><b>5 min · Compare.</b> Same scenario, different canvases: where did tables disagree?</li>
</ol>

<div class="callout mt-6">Keep your canvas. You need it for the discussion at 11:45.</div>

<!--
If the room is small or the wall space is bad: replace the gallery walk with 2-minute pitches, one per scenario.
Watch for tables that only fill system/service rows: push them to the data and model rows, and to the label lag line.
Co-teacher: walk the room during the design phase and photograph each canvas before the gallery walk.
-->

---
layout: center
class: text-center
---

<div class="kicker">11:30–12:00 · Lecture and discussion</div>

# From signal to action

---
class: px-12 py-9
---

<div class="kicker">Lecture 3 · Alerts</div>

# The Goldilocks problem

<div class="grid grid-cols-2 gap-10 mt-6">
<div class="col">
<h4>Too many alerts</h4>
<p>People learn to ignore them. The real alarm drowns in noise. Remember Knight Capital's 97 e-mails nobody read.</p>
</div>
<div class="col">
<h4>Too few alerts</h4>
<p>The problem compounds for weeks. By the time someone notices, the cost is high: "New sensor, same model".</p>
</div>
</div>

<h4 class="mt-7">Why it is harder for ML</h4>

<ul class="mt-2">
<li><b>Feedback is late:</b> the label lag hides the metric you care most about.</li>
<li><b>Drift tests are noisy:</b> with enough data everything is "significant", and benign variation trips them.</li>
<li><b>Context decides:</b> a 3-point accuracy drop is noise for one task and a crisis for another.</li>
</ul>

<div class="footline">[5] Shankar et al., <i>Operationalizing Machine Learning: An Interview Study</i>, 2022.<br>[6] U.S. SEC, <i>In the Matter of Knight Capital Americas LLC</i>, 2013.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 3 · The action ladder</div>

# Not every alarm means "retrain"

<div class="ladder mt-5">
<div class="rung"><b>1 · Ignore</b><span>benign, expected, or below the threshold that matters</span></div>
<div class="rung"><b>2 · Investigate</b><span>look at the window: real change, or a broken pipeline?</span></div>
<div class="rung"><b>3 · Roll back</b><span>serve the previous model version while you think</span></div>
<div class="rung"><b>4 · Relabel</b><span>get labels for the new data: analysts check a sample</span></div>
<div class="rung"><b>5 · Retrain</b><span>new data version → new model version, through the same gates</span></div>
<div class="rung"><b>6 · Redesign</b><span>the task, classes or inputs no longer fit the mission</span></div>
</div>

<div class="grid grid-cols-2 gap-8 mt-4 text-sm">
<div>Each rung up costs more time and more people. <b>Climb only as far as you have to.</b></div>
<div>Every alert needs an <b>owner</b> and a <b>runbook</b>: who looks, what they check first, when they climb a rung.</div>
</div>

<style>
.ladder { display: flex; flex-direction: column-reverse; gap: 4px; }
.rung { display: grid; grid-template-columns: 9rem 1fr; border-left: 4px solid var(--dtu); background: #fff; padding: 0.32rem 0.7rem; font-size: 0.84rem; }
.rung span { color: var(--muted); }
.rung:nth-child(1) { margin-left: 0; } .rung:nth-child(2) { margin-left: 1.5rem; } .rung:nth-child(3) { margin-left: 3rem; }
.rung:nth-child(4) { margin-left: 4.5rem; } .rung:nth-child(5) { margin-left: 6rem; } .rung:nth-child(6) { margin-left: 7.5rem; }
</style>

<!--
The ladder is drawn bottom-up: ignore at the bottom, redesign at the top. Ask: for the batch 5 haze, which rung? (Investigate → relabel a sample → retrain on landed batch 5; roll back doesn't help because the old model has the same problem.)
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 3 · Getting labels</div>

# In an air gap, your analysts are the labellers

<div class="grid grid-cols-3 gap-7 mt-6">
<div class="col">
<span class="tag">Hand labels</span>
<h4>Someone checks</h4>
<p class="text-sm">An analyst reviews a sample of tiles. High quality, slow, expensive, and you can't send it to an outside labelling service.</p>
</div>
<div class="col">
<span class="tag">Natural labels</span>
<h4>The world tells you</h4>
<p class="text-sm">The analyst corrects a class in their tool, or a field report confirms it. Free, if the tool records the correction.</p>
</div>
<div class="col">
<span class="tag">Programmatic labels</span>
<h4>Rules and proxies</h4>
<p class="text-sm">A map layer, a second sensor, or a heuristic gives approximate labels. Cheap and noisy.</p>
</div>
</div>

<div class="callout mt-6"><b>Watch the feedback loop:</b> if analysts only check the tiles the model flagged, the labels only ever cover what the model already believes. Sample some unflagged tiles too.</div>

<!--
Design the analyst tool so corrections are recorded with the request id and model version. That is the cheapest monitoring investment there is.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 3 · Retraining</div>

# When to retrain, and how to do it safely

<div class="grid grid-cols-2 gap-10 mt-5">
<div>

#### Triggers

<ol class="steps mt-1">
<li><b>Performance:</b> accuracy on labelled windows drops below a threshold</li>
<li><b>Drift:</b> a sustained drift alarm, after investigation</li>
<li><b>Volume:</b> enough new labelled data has landed</li>
<li><b>Schedule:</b> every quarter, whatever happens</li>
</ol>

<div class="callout mt-4">A retrained model goes through <b>the same gates</b> as the first one. That is Module 4's "Automate".</div>

</div>
<div>

#### Acting without betting everything

<div class="col mt-1">
<h4>Shadow</h4>
<p class="text-sm">The new model version sees the same traffic and logs its answers, but nobody acts on them. Compare, then switch.</p>
</div>
<div class="col mt-3">
<h4>Canary</h4>
<p class="text-sm">A small share of requests (say 5%) goes to the new version. Watch the four layers. Widen gradually.</p>
</div>
<div class="small mt-3">A/B testing compares outcomes between versions: rarely possible when the outcome is hard to measure.</div>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 3 · Closing the loop</div>

# Monitor → Feedback → Data

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-4 items-center">
<div class="flex justify-center"><LifecycleRing :size="340" :highlight="['Monitor', 'Feedback', 'Data']" center="EuroSAT triage" /></div>
<div>

What monitoring sees becomes a decision. Some decisions are new data:

<ul class="mt-3">
<li>labels for a production window,</li>
<li>a new batch that lands in bronze,</li>
<li>a new data version, a new model version.</li>
</ul>

<div class="mt-4">That is what turns the line into a <b>loop</b>.</div>

<div class="callout mt-5"><b>Humans stay in the loop</b> where context matters: is the alarm real, is the change benign, is retraining worth it?</div>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Discussion · 15 minutes</div>

# Automate it, or wake a human?

<div class="grid grid-cols-2 gap-10 mt-7">
<div class="col">
<h4>1 · From your canvas</h4>
<p>Which alarm would you let trigger an action <b>automatically</b>? Which rung of the ladder?</p>
</div>
<div class="col">
<h4>2 · And the opposite</h4>
<p>Which alarm must always go to a <b>human</b> first? Who, and how fast?</p>
</div>
</div>

<div v-click class="callout mt-8">
<b>Closing prompt: the benign shift.</b> The provider improves its sensor. The drift alarm fires on every metric, and when labels arrive, accuracy is <b>unchanged</b>. Was the alarm wrong? Is every alarm an action?
</div>

<!--
One table per scenario answers 1 and 2 (about 2 min each). Then the closing prompt for the whole room.
Where to land the benign shift: the alarm was right (the data changed); the action was "ignore" or "update the reference data". An alarm is a question, not an answer. That's why the ladder starts at ignore and investigate.
New terms from the room go on the vocabulary sheet (co-teacher records them).
-->

---
class: px-12 py-9
---

<div class="kicker">Module 3 · Summary</div>

# What to take with you

<ol class="steps mt-6">
<li>A model version becomes useful only as a <b>service</b>; the same API and container are what you monitor.</li>
<li>Watch all <b>four monitoring layers</b>. The system can be green while the model is wrong.</li>
<li>Labels arrive late. Until then, <b>drift</b> in inputs and predictions is your early warning, measured on <b>production windows</b> against <b>reference data</b> found through lineage.</li>
<li>Every alarm needs an <b>owner</b>, a <b>runbook</b> and a place on the <b>action ladder</b>. Most alarms are questions, not answers.</li>
</ol>

<div class="footline">New on the vocabulary sheet: monitoring layer, production window, reference data, drift (covariate / label / concept shift), label lag.</div>

---
class: px-12 py-9
---

<div class="kicker">Module 3 · Take home</div>

# Optional take-home exercise

<div class="grid grid-cols-3 gap-6 mt-6">
<div class="col">
<span class="tag">1</span>
<h4>A dashboard</h4>
<p class="text-sm">Add Grafana to the Compose file and build a dashboard over the Prometheus data, one row per layer. <code>http://localhost:3000</code></p>
</div>
<div class="col">
<span class="tag">2</span>
<h4>A second opinion</h4>
<p class="text-sm">Run an Evidently drift report on reference data vs. batches 5 and 6. Does it agree with your KS and PSI? What does batch 6 show?</p>
</div>
<div class="col">
<span class="tag">3 · Stretch</span>
<h4>Close the loop</h4>
<p class="text-sm">Add a Prometheus alert rule on the drift gauge. Then land batch 5, retrain, and check that the new model version's lineage shows it.</p>
</div>
</div>

<div class="callout mt-6">Instructions: <code>3-monitoring/take-home.md</code>. Extra stretch: write the <code>/predict</code> service yourself, from scratch.</div>

---
class: px-12 py-9
---

<div class="kicker">Module 3 · Next</div>

# After lunch: Scalability

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-center">
<div>

We can now **reproduce** a model and **observe** it in production.

<div class="mt-4">Module 4 asks what happens when everything grows: more runs, more data, more users, and more change. It ends by automating the loop we closed by hand this morning.</div>

<div class="callout mt-6"><b>Lunch until 13:00.</b> Module 4 starts in the folder <code>4-scalability/start</code>, with everything from this morning solved.</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="300" :highlight="['Experiment', 'Train', 'Deploy', 'Feedback']" center="" /></div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Module 3 · Sources</div>

# Sources

<ul class="text-xs sources mt-4">
<li>[1] Skafte Detlefsen, N. <i>Machine Learning Operations</i> (DTU 02476), days 8 and 11. skaftenicki.github.io/dtu_mlops.</li>
<li>[2] Huyen, C. <i>Designing Machine Learning Systems</i>. O'Reilly, 2022, ch. 7 (deployment) and ch. 8 (data distribution shifts and monitoring).</li>
<li>[3] Rabanser, S., Günnemann, S. &amp; Lipton, Z. <i>Failing Loudly: An Empirical Study of Methods for Detecting Dataset Shift</i>. NeurIPS 2019.</li>
<li>[4] Prometheus documentation: metric types, <code>rate()</code> and <code>histogram_quantile()</code>. prometheus.io/docs.</li>
<li>[5] Shankar, S., Garcia, R., Hellerstein, J. M. &amp; Parameswaran, A. G. <i>Operationalizing Machine Learning: An Interview Study</i>. arXiv:2209.09125, 2022.</li>
<li>[6] U.S. Securities and Exchange Commission. Administrative order, Release No. 34-70694, <i>In the Matter of Knight Capital Americas LLC</i>, 2013.</li>
<li>[7] Sculley, D. et al. <i>Hidden Technical Debt in Machine Learning Systems</i>. NeurIPS 2015.</li>
<li>[8] Lipton, Z., Wang, Y.-X. &amp; Smola, A. <i>Detecting and Correcting for Label Shift with Black Box Predictors</i>. ICML 2018.</li>
<li>[9] Breck, E. et al. <i>The ML Test Score: A Rubric for ML Production Readiness and Technical Debt Reduction</i>. IEEE Big Data 2017.</li>
</ul>

<style>
.sources { list-style: none; padding-left: 0; }
.sources li { margin-bottom: 0.45rem; }
</style>
