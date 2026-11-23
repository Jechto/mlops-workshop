---
theme: default
title: "Module 4: Scalability"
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

# Module 4: Scalability

<p class="lede">How do we move from one experiment, model or user to many?</p>

<div class="flex justify-center mt-6"><img src="/img/title-retrain.png" alt="Model decay and regular retraining" style="max-height: 250px; max-width: 80%" /></div>

<div class="footline">Build something better before building more.</div>

<!--
Last module. VPS needed for both hands-ons (13:40 and 15:20).
Before the module: check that the room's VPSs still have the Module 3 Compose stack running. The first thing the hands-on does is take it down (RAM).
-->

---
class: px-12 py-9
---

<div class="kicker">Module 4 · This afternoon</div>

# From one to many, then on autopilot

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-7">
<div>

| | |
|---|---|
| 13:00 | **Lecture:** the dimensions of scale |
| 13:40 | **Hands-on:** running many experiments |
| 14:30 | *Break* |
| 14:45 | **Lecture and discussion:** scheduling and sharing compute |
| 15:20 | **If time allows:** Automate (continuous ML) |
| 15:50 | **Workshop wrap-up** |

</div>
<div>

#### The goal of this module

<div class="mt-2">Know <b>which axis</b> you are scaling along, <b>where it stops</b>, and what to do before you buy more hardware.</div>

<div class="callout mt-5">Scale only what is <b>reproducible</b> and <b>observed</b>.</div>

<div class="small mt-5">Yesterday: <b>Better</b>. Understand → Reproduce.<br>Today: <b>More</b>. Observe → <b>Scale → Automate</b>.</div>

</div>
</div>

---
layout: center
class: text-center
---

<div class="kicker">13:00–13:40</div>

# Lecture: the dimensions of scale

<p class="lede">More of what, and where does it stop?</p>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Why now, and not on day 1</div>

# Scale only what is reproducible and observed

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="col">
<span class="tag">Without Module 2</span>
<h4>Many runs nobody can explain</h4>
<p class="text-sm">A sweep of 50 runs without lineage gives you 50 numbers you can't rebuild or compare. You have scaled the confusion.</p>
</div>
<div class="col">
<span class="tag">Without Module 3</span>
<h4>More users, no eyes</h4>
<p class="text-sm">Ten replicas of a model nobody monitors fail ten times faster and nobody notices.</p>
</div>
<div class="col">
<span class="tag solid">With both</span>
<h4>Scaling is a multiplier</h4>
<p class="text-sm">It multiplies whatever you have. Make sure that is a working system first.</p>
</div>
</div>

<div v-click class="callout mt-8">"Premature optimisation is the root of all evil." Scaling is optimisation. Do it when you have a working system <b>and a requirement</b> it doesn't meet.</div>

<div class="footline">[1] Knuth, <i>Structured Programming with go to Statements</i>, Computing Surveys, 1974.</div>

<!--
~5 min motto callback. Yesterday's motto, today's corollary. "When can we start?" from DTU day12: only when the thing works and someone needs more of it.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Remember the backlog?</div>

# The card from yesterday's game

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-7 items-center">
<div class="col">
<span class="tag">Card 3</span>
<h4>The backlog</h4>
<p class="text-sm">A collection of 2 million new tiles arrives at once. Inference on the single CPU server will take nine days, but the analysts need results this week.</p>
</div>
<div>

"Scalable compute" was one answer. But <b>more of what</b>?

<ul class="mt-3">
<li>More <b>machines</b>?</li>
<li>Cheaper <b>predictions</b>, so the same machine does more?</li>
<li>A <b>smaller model</b>?</li>
<li>Do all 2 million tiles even need a prediction this week?</li>
</ul>

<div class="callout mt-5">"Scale" is not one problem. It is at least four.</div>

</div>
</div>

<!--
Callback to Module 1's failure-mode game. Let one or two people answer before the bullets.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The four axes of scale</div>

# More runs, more data, more users, more change

<div class="mt-4 flex justify-center">
<ScaleAxes />
</div>

<div v-click class="callout mt-4 text-center"><b>Show of hands:</b> which axis hits your organisation first?</div>

<!--
~20 min for the four axes in total. Start with the show of hands: one hand per person, one axis. Note the winner and come back to it in the wrap-up.
Every axis stops scaling at its own bottleneck. Buying more hardware only helps on the axes where hardware is the bottleneck. "More change" is the one where the bottleneck is people.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Axis 1 · More runs</div>

# One run answers nothing. A question needs many.

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-4">
<div>

<ol class="steps text-sm">
<li><b>Run:</b> one training execution with a fixed configuration, data version and code version.</li>
<li><b>Sweep:</b> many runs launched together over a space of configurations. Grid and random search are sweeps.</li>
<li><b>Hyperparameter optimisation (HPO):</b> a sweep where each new configuration is chosen <b>from the results so far</b>.</li>
<li><b>Experiment:</b> the named group of runs that answers one question.</li>
</ol>

</div>
<div class="flex flex-col items-center">
<ScaleAxes active="runs" :detail="false" />
<div class="small mt-4">Stops at <b>compute</b>: how many runs fit on the machines at once. You will measure exactly where in 40 minutes.</div>
<div class="callout mt-3 text-sm">Random search beats grid search when only a few hyperparameters matter, and HPO beats both when runs are expensive.</div>
</div>
</div>

<div class="footline">[2] Bergstra &amp; Bengio, <i>Random Search for Hyper-Parameter Optimization</i>, JMLR 2012.<br>[3] Akiba et al., <i>Optuna</i>, KDD 2019.</div>

<!--
Preview of the hands-on. Emphasise the vocabulary: we say "run" for one execution and "experiment" for the group. Optuna calls them trial and study: that is the tool's name, not ours.
The lineage point: every run in the sweep gets the same lineage tags as yesterday's single run. That is what makes 50 runs comparable.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Axis 2 · More data</div>

# Batches keep landing, and every retrain gets longer

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-6">
<div>

<div class="text-sm">On your VPS: 5k images train in about 1.5 min. All 21.6k training images take <b>93 s per epoch</b>. Every batch that lands makes the next retrain longer.</div>

<div class="grid grid-cols-2 gap-x-5 gap-y-3 mt-4">
<div class="col"><h4>Feed the model</h4><p class="text-sm">Parallel loading (<code>num_workers</code>), prefetching. A GPU waiting for JPEGs is an expensive heater.</p></div>
<div class="col"><h4>Fewer, bigger files</h4><p class="text-sm">27,000 small JPEGs read slowly. WebDataset, Parquet or HDF5 shards read in big chunks.</p></div>
<div class="col"><h4>Smaller numbers</h4><p class="text-sm">Mixed precision: 16-bit maths where safe, 32-bit where it matters.</p></div>
<div class="col"><h4>More devices</h4><p class="text-sm">Split the data over several devices (data parallel). More in a few slides.</p></div>
</div>

</div>
<div class="flex flex-col items-center">
<ScaleAxes active="data" :detail="false" />
<div class="small mt-4">Stops at <b>memory and I/O</b>: the data no longer fits, or can't be read as fast as the model consumes it.</div>
</div>
</div>

<div class="footline">[4] Micikevicius et al., <i>Mixed Precision Training</i>, ICLR 2018.</div>

<!--
From DTU day12: data loading tips, data formats, prefetching, AMP. Keep it at the level of "which lever exists"; no code.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Axis 3 · More users</div>

# Make each request cheaper before adding replicas

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-4">
<div>

<ol class="steps text-sm">
<li><b>Batching:</b> predict on 256 tiles at once, not 256 times on one. The backlog card is a batch job, not 2 million requests.</li>
<li><b>Caching:</b> the same tile, the same model version, the same answer. Don't compute it twice.</li>
<li><b>Quantisation:</b> 32-bit weights to 8-bit. About 4× smaller, often faster on CPU. Check that accuracy holds: that is a gate, see 15:20.</li>
<li><b>Replicas:</b> only now, run more copies behind a load balancer.</li>
</ol>

<div class="callout mt-3 text-sm">Replicas multiply cost. The first three divide it.</div>

</div>
<div class="flex flex-col items-center">
<ScaleAxes active="users" :detail="false" />
<div class="small mt-4">Stops at <b>latency and cost per request</b>. Module 3's service layer tells you when.</div>
</div>
</div>

<div class="footline">[5] Jacob et al., <i>Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference</i>, CVPR 2018.</div>

<!--
The order is the point. Most teams jump straight to step 4.
Quantisation is one of the take-home exercises: measure size, latency and holdout accuracy before and after, and see whether it passes the quality gate.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Axis 3 · Implementations</div>

# Serving engines do steps 1–4 for you

<div class="mt-6">

| Capability | What it gives you | Implementations |
|---|---|---|
| **Dynamic batching** | Collects single requests into batches on the server | Triton Inference Server, BentoML, TorchServe |
| **Many models, many versions** | Load, swap and roll back model versions without a restart | Triton, KServe, BentoML |
| **Autoscaling replicas** | More copies under load, fewer at night | KServe (on Kubernetes), BentoML |
| **LLM-specific serving** | Token batching, key-value cache management | vLLM, Triton |

</div>

<div class="callout mt-6 text-sm">All open source, all run air-gapped. Yesterday's FastAPI service is the hand-rolled version: fine for one model and a few users. TorchServe is now in limited maintenance: check a project's health before you depend on it.</div>

<!--
One slide, not a survey. The point: these are implementations of capabilities, same framing as the whole workshop. Don't go deeper unless asked.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Axis 3 · Several modalities</div>

# Speed is a requirement you set, per stream

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-5">
<div class="text-sm">

| Stream | Shape of the work | Speed that matters |
|---|---|---|
| **Images** | Many small inputs | Throughput: batch them |
| **Audio** | Long inputs, GPU-heavy | Hours of audio per hour |
| **Documents** | OCR, then an LLM | Tokens per second, cost per page |
| **Analyst search** | One person waiting | p95 latency |

</div>
<div>

<div class="col">
<h4>One service per modality</h4>
<p class="text-sm">Each scales, updates and rolls back on its own. More services to run and monitor.</p>
</div>

<div class="col mt-5">
<h4>One combined model</h4>
<p class="text-sm">One artefact, one version. The slowest modality sets the pace, and one bad stream blocks a release for all of them.</p>
</div>

</div>
</div>

<div class="callout mt-5">Write the latency or throughput target for each stream <b>before</b> choosing hardware or a serving engine. Without a target, "fast enough" is never decided.</div>

<!--
Most of the room's pipelines mix images, audio and text. Usual answer: one service per modality, combined downstream, with GPUs shared by a scheduler (after the break). Not every stream needs to be real-time: the 600 hours of audio a week is a batch job with a throughput target.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Axis 4 · More change</div>

# New data, new code, new people, every week

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-6">
<div>

<div>Yesterday batch 4 landed, then batch 5 with haze. Today batch 7 lands. Next month a new colleague changes the augmentation.</div>

<div class="mt-4">Each change needs the same steps: pull, test, retrain, evaluate, compare, register, promote. Done by hand, each step is a chance to skip one.</div>

<div class="callout mt-6">This axis stops at <b>people</b>. More hardware doesn't help. <b>Automation</b> does: the same checks, every time, for every change. That is the 15:20 slot.</div>

</div>
<div class="flex flex-col items-center">
<ScaleAxes active="change" :detail="false" />
</div>
</div>

<!--
Teaser only. Point back at Module 1's Knight Capital story: a manual deploy to eight servers, one missed. That is what "stops at people" looks like.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Compute</div>

# Devices, and the memory that comes with them

<div class="grid grid-cols-3 gap-7 mt-6">
<div class="col">
<h4>CPU</h4>
<p class="text-sm">General purpose. Tens to a few hundred cores. Lots of cheap memory. Your VPS: 4 shared vCPUs, 8 GB.</p>
</div>
<div class="col">
<h4>GPU</h4>
<p class="text-sm">Thousands of simple cores doing the same operation on many numbers. Tens to a few hundred GB of fast memory per device.</p>
</div>
<div class="col">
<h4>TPU and other accelerators</h4>
<p class="text-sm">Built for matrix multiplication only. Even more parallel, even more specialised.</p>
</div>
</div>

<div class="grid grid-cols-2 gap-10 mt-7">
<div class="callout text-sm"><b>Memory decides what is possible:</b> how large a model, how large a batch, how large an image. Speed decides how long it takes.</div>
<div class="callout text-sm"><b>The data has to get there:</b> moving data between CPU memory, GPU memory and other machines is often slower than the maths.</div>
</div>

<!--
~7 min on compute in total (this slide and the next two). From DTU day12, with the memory numbers made vague on purpose: they go out of date every year.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Compute · The key trade-off</div>

# More devices means more talking between them

<div class="grid grid-cols-2 gap-10 mt-5">
<div>

#### Distributed data parallel (DDP)

<div class="par mt-2">
<div class="dev"><b>Device 1</b><div class="m full">whole model</div><div class="d">data shard 1</div></div>
<div class="dev"><b>Device 2</b><div class="m full">whole model</div><div class="d">data shard 2</div></div>
<div class="dev"><b>Device 3</b><div class="m full">whole model</div><div class="d">data shard 3</div></div>
</div>
<div class="sync">⇄ average the gradients every step</div>
<p class="text-sm mt-2">Simple and fast. The model must fit on one device.</p>

</div>
<div>

#### Fully sharded data parallel (FSDP)

<div class="par mt-2">
<div class="dev"><b>Device 1</b><div class="m">model part 1</div><div class="d">data shard 1</div></div>
<div class="dev"><b>Device 2</b><div class="m">model part 2</div><div class="d">data shard 2</div></div>
<div class="dev"><b>Device 3</b><div class="m">model part 3</div><div class="d">data shard 3</div></div>
</div>
<div class="sync">⇄ fetch the missing parts for each layer, every step</div>
<p class="text-sm mt-2">Fits much larger models. Costs more communication.</p>

</div>
</div>

<div class="callout mt-5 text-sm"><b>Communication overhead vs. device utilisation.</b> Distributing only pays when the devices spend more time computing than waiting for each other. And don't hand-roll it: <code>torchrun</code>, PyTorch Lightning or Hugging Face Accelerate do it in a few lines.</div>

<div class="footline">[6] Li et al., <i>PyTorch Distributed</i>, VLDB 2020.<br>[7] Zhao et al., <i>PyTorch FSDP</i>, VLDB 2023.</div>

<style>
.par { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; }
.dev { border: 1.5px solid #cfc8c0; background: #fff; border-radius: 3px; padding: 5px; font-size: 0.7rem; text-align: center; }
.dev .m { margin-top: 4px; padding: 3px 0; background: #e7c4c4; color: #5a0000; border-radius: 2px; }
.dev .m.full { background: var(--dtu); color: #fff; }
.dev .d { margin-top: 3px; padding: 3px 0; background: var(--tint); border-radius: 2px; }
.sync { margin-top: 5px; text-align: center; font-size: 0.75rem; color: var(--dtu); font-weight: 600; }
</style>

<!--
One picture each, no collective-operations detail. "Model parallelism: just don't" (DTU day12): use a framework.
The take-home has a CPU DDP exercise that shows it is NOT faster on 4 shared vCPUs: communication overhead wins.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Compute · The cloud</div>

# The cloud is a rented scheduler, storage and services

<div class="mt-5">

| What you get | In a public cloud | In an enclave (same capability) |
|---|---|---|
| **Scale up and down on demand** | Rent more machines by the minute | A shared cluster with a scheduler (SLURM, Kubernetes) |
| **No hardware to run yourself** | Someone else's problem | A platform team's problem: it is still somebody's job |
| **Managed services** (registry, storage, tracking) | Click to enable | Run them yourself: MLflow, MinIO, a container registry |
| **Data control** | A third party holds your data | Stays inside, by design |
| **Cost** | Pay as you go, easy to overspend | Paid up front, easy to under-use |

</div>

<div class="callout mt-5 text-sm">Air-gapped doesn't mean no cloud capabilities. It means you run them yourself: a private cloud, Kubernetes or SLURM.</div>

<!--
DTU day7's pros/cons table, reframed. One slide only: no vendor survey. Ask: "which of these rows do you already have inside?"
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · How do I know I'm bottlenecked?</div>

# Measure before you scale

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-6">
<div>

| You see | The bottleneck is probably |
|---|---|
| CPU or GPU at 100% | Compute: scale out, or make the model cheaper |
| GPU at 30%, CPU busy | Data loading: more workers, better formats |
| Memory at the limit | Batch or model size, too many processes |
| Everything idle, still slow | I/O or waiting on something else |

</div>
<div>

This is Module 3's <b>system layer</b>, pointed at training instead of serving.

<div class="mt-3 text-sm"><code>htop</code>, <code>nvidia-smi</code>, Prometheus node exporter, or MLflow's system metrics logged next to each run.</div>

<div class="callout mt-5"><b>In the hands-on:</b> before you run anything, write down what you <b>predict</b>. Then measure.</div>

</div>
</div>

<!--
~3 min. Leads straight into the hands-on.
-->

---
layout: center
class: text-center
---

<div class="kicker">13:40–14:30</div>

# Hands-on: running many experiments

<p class="lede">Predict, measure, then let the optimiser choose</p>

---
class: px-12 py-9
---

<div class="kicker">Hands-on · Setup · 5 min</div>

# First, free the memory

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-6">
<div>

```bash
cd ~/mlops-workshop/4-scalability/start
docker compose down          # stop Module 3's service and Prometheus
make data                    # gold for this folder
make mlflow                  # in a second terminal, if it isn't running
```

<div class="mt-4">Instructions: <code>4-scalability/hands-on-1-hpo.md</code></div>

</div>
<div>

<div class="callout"><b>Why <code>docker compose down</code>?</b> Each training process peaks at about <b>1 GB</b>, MLflow at 0.5 GB. Four runs plus MLflow use more than half of your 7.8 GB, and the VPS has <b>no swap</b>.</div>

<div class="small mt-5">Work in pairs: one VPS runs, both predict and discuss.</div>

</div>
</div>

<!--
Do not skip `docker compose down`. With the Module 3 stack still running, four workers can trigger the OOM killer, which can freeze the ThinLinc session.
The repo is pre-cloned to ~/mlops-workshop on every VPS by instructor/scripts/provision.sh.
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on · Part A · 15 min</div>

# Predict, then measure

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5">
<div>

Four fixed configurations in <code>configs/sweep.yaml</code>. Two ways to run them on 4 vCPUs:

```bash
make sweep JOBS=1 THREADS=4   # one run at a time, 4 threads each
make sweep JOBS=4 THREADS=1   # four runs at once, 1 thread each
```

<div class="mt-3 text-sm">Each takes about 2 minutes. Note the <b>wall-clock time</b> and <b>runs per minute</b>.</div>

</div>
<div>

<ol class="steps">
<li><b>Before running:</b> how much faster will <code>JOBS=4</code> be? Write it down.</li>
<li>Run both. Fill in the table in the sheet.</li>
<li>Explain the gap between your guess and the result.</li>
</ol>

<div class="callout mt-4 text-sm"><b>Think, don't run:</b> what would <code>JOBS=8 THREADS=1</code> do?</div>

</div>
</div>

<!--
Get every pair to commit to a number before they run anything. Most will guess 3–4×.
NEVER let anyone run JOBS=8: 8 × ~1 GB plus MLflow ≈ 9 GB on a 7.8 GB machine with no swap → OOM kill, which can take ThinLinc down with it.
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on · Part A · What we measured</div>

# About 1.2×, not 4×

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-6 items-center">
<div class="text-center">
<div style="font-size: 4rem; font-weight: 700; color: var(--dtu); line-height: 1">1.2×</div>
<div class="small mt-3">four 1-thread runs vs. one 4-thread run<br>on a participant VPS (372 s vs. 312 s<br>for the same 4 epochs of work)</div>
</div>
<div>

<ul>
<li>The ceiling is the <b>4 vCPUs</b>. One 4-thread run already uses most of them.</li>
<li>Parallel runs win a little, because one run with 4 threads spends some time waiting on itself (small layers, synchronisation).</li>
<li><b>JOBS=8:</b> twice as many processes as cores, and about 9 GB of RAM on an 8 GB machine. The kernel kills a process, possibly your desktop session.</li>
</ul>

<div class="callout mt-5 text-sm">More runs only scales with more <b>hardware</b>. On a fixed machine, the win is in <b>choosing better runs</b>: that is Part B.</div>

</div>
</div>

<!--
Ask two or three pairs for their numbers first. Then reveal. Benchmark source: vps-benchmark-results.txt (one 4-thread run: ~93 s/epoch; four 1-thread runs: ~312 s wall for one epoch each). The built `make sweep` on a laptop pinned to 4 cores: 84 s (JOBS=1 THREADS=4) vs. 72 s (JOBS=4 THREADS=1), about 1.15×. Expect participants' numbers between 1.1× and 1.3×.
Discussion: where is the bottleneck? (compute: 4 vCPUs). What would change it? (more machines; a scheduler that spreads runs over them: that is 14:45.)
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on · Part B · 25 min</div>

# From a sweep to hyperparameter optimisation

<div class="grid grid-cols-[1.15fr_1fr] gap-8 mt-5">
<div>

Fill the three gaps in <code>hpo.py</code> (about 10 lines):

<ol class="steps">
<li><b>Suggest</b> a configuration: learning rate (log scale), weight decay, width, dropout.</li>
<li><b>Return</b> the validation accuracy, so the optimiser can learn from it.</li>
<li><b>Log</b> every trial as an MLflow run in one experiment, with yesterday's lineage tags.</li>
</ol>

```bash
make hpo    # 4 workers, 1 thread each, shared storage
```

</div>
<div>

<div class="text-sm">Each trial: 5k images, 2 epochs, 1 thread, about <b>2 minutes</b>. Four workers do about <b>2 trials per minute</b>.</div>

<ul class="mt-3 text-sm">
<li>Watch <b>optuna-dashboard</b> at <code>localhost:8080</code>: history, importance, parallel coordinates.</li>
<li>Compare with <b>MLflow</b> at <code>localhost:5000</code>.</li>
<li>Compare the best trial with the production run. Fair? Don't register it.</li>
</ul>

<div class="small mt-4">Optuna's own names: <i>study</i> = our experiment, <i>trial</i> = our run.</div>

</div>
</div>

<!--
Stuck on syntax? The VS Code AI extension is an acceptable fallback for the gaps. Pruning is in the take-home.
At ~2 trials/min, 15 minutes of HPO gives each VPS about 30 trials.
4-scalability/solution-part1 is the solution state after this part.
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on · Partner question · 5 min</div>

# Your best run beat the baseline by 2 percentage points

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-7">
<div>

<div class="callout"><b>Real improvement, or seed noise?</b> How would you find out, and what would convince your partner?</div>

<div v-click class="mt-6">
<ul>
<li>Yesterday's partner check allowed <b>±0.5 pp</b> for the <i>same</i> run. Two epochs on 5k images is noisier than that.</li>
<li>The best of 30 noisy runs is <b>optimistically biased</b>: you picked the luckiest one.</li>
<li>Re-run the winner and the baseline with <b>3 seeds each</b> on a set the optimiser never saw.</li>
</ul>
</div>

</div>
<div class="flex justify-center">
<ScaleAxes active="runs" :detail="false" />
</div>
</div>

<div class="footline">[8] Cawley &amp; Talbot, <i>On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation</i>, JMLR 2010.</div>

<!--
The click reveals our answer after the pairs have talked for 3 minutes. "A set the optimiser never saw" is the holdout set: setup for 15:20.
-->

---
layout: center
class: text-center
---

<div class="kicker">14:30–14:45</div>

# Break

<p class="lede">Leave your VPS logged in. Compose stays down.</p>

---
layout: center
class: text-center
---

<div class="kicker">14:45–15:20</div>

# Lecture and discussion: scheduling and sharing compute

<p class="lede">Many people, many jobs, a few GPUs</p>

---
class: px-12 py-9
---

<div class="kicker">Scheduling · The problem</div>

# Scarce GPUs, and everybody wants them now

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="col">
<h4>The sweep that ate the cluster</h4>
<p class="text-sm">One person starts 200 HPO trials on Friday. Nobody else gets a GPU until Tuesday.</p>
</div>
<div class="col">
<h4>The three-week job</h4>
<p class="text-sm">A training run that holds 4 GPUs for three weeks, and loses everything when the machine reboots on day 19.</p>
</div>
<div class="col">
<h4>The reserved, idle GPU</h4>
<p class="text-sm">"I might need it later." A notebook kernel holding a GPU and 80 GB of memory over the weekend.</p>
</div>
</div>

<div class="callout mt-8">Without rules, the rule is <b>first come, keep forever</b>. A scheduler turns sharing rules into something a machine enforces.</div>

<!--
~20 min lecture in total. Ask: who has seen one of these? Usually all three get hands.
-->

---
class: px-12 py-9
---

<div class="kicker">Scheduling · The toolbox</div>

# What a scheduler gives you

<div class="grid grid-cols-3 gap-x-8 gap-y-5 mt-6">
<div class="col"><h4>Queues</h4><p class="text-sm">Jobs wait for resources instead of fighting over them.</p></div>
<div class="col"><h4>Priorities</h4><p class="text-sm">The production retrain goes before your sweep.</p></div>
<div class="col"><h4>Quotas</h4><p class="text-sm">At most N GPUs per person or team at once.</p></div>
<div class="col"><h4>Fair share</h4><p class="text-sm">Who used a lot recently waits a bit longer next time.</p></div>
<div class="col"><h4>Preemption</h4><p class="text-sm">A higher-priority job can stop a lower-priority one.</p></div>
<div class="col"><h4>Checkpointing</h4><p class="text-sm">Save state regularly, so preemption costs minutes, not days.</p></div>
</div>

<div class="callout mt-7 text-sm"><b>Preemption is only fair if checkpointing is cheap.</b> A job that can resume is a job the scheduler can move.</div>

<!--
These six words are what the table discussion uses. Leave this slide up during the discussion if possible (or the next one).
-->

---
class: px-12 py-9
---

<div class="kicker">Scheduling · The unit of scheduling</div>

# The container is what gets scheduled

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-6">
<div>

A job a scheduler can run anywhere is:

<ol class="steps mt-3">
<li>a <b>container image</b> (the environment, pinned)</li>
<li>a <b>command</b> and a <b>config</b></li>
<li>a <b>data version</b> it reads</li>
<li>the <b>resources</b> it asks for: CPUs, GPUs, memory, time</li>
</ol>

</div>
<div>

<div class="callout">This is Module 2's reproducibility list, used for something else. A job that only runs on <i>your</i> machine <b>can't be scheduled</b> onto anyone else's.</div>

<div class="small mt-5">Reproducibility pays back twice: once for trust, once for sharing compute.</div>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Scheduling · Implementations</div>

# What <code>make</code> doesn't do

<div class="grid grid-cols-2 gap-10 mt-6">
<div>

#### Orchestrators: pipelines with memory

<div class="text-sm mt-2"><code>make</code> runs steps in order on one machine. An orchestrator adds:</div>

<ul class="mt-2 text-sm">
<li><b>Retries</b> when a step fails</li>
<li><b>Schedules</b> and event triggers ("batch landed")</li>
<li><b>Distribution</b> of steps over machines</li>
<li><b>History</b>: which run of the pipeline did what</li>
</ul>

<div class="small mt-3">Prefect, Dagster, Apache Airflow</div>

</div>
<div>

#### Schedulers: who runs where, and when

<div class="mt-2">

| | |
|---|---|
| **SLURM** | HPC clusters; queues, quotas, fair share |
| **Kubernetes** + Kueue or Volcano | Containers; batch queues and quotas on top |
| **Ray** | Python-native; tasks, HPO, serving |

</div>

</div>
</div>

<div class="callout mt-5 text-sm">All open source, all run inside an air gap. Pick by what your platform team already runs.</div>

---
class: px-12 py-9
---

<div class="kicker">Table discussion · 15 min</div>

# Your team gets one 8-GPU server for 12 people

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-6">
<div>

<div class="callout"><b>Write its sharing rules.</b> One page, as the team would actually agree to them.</div>

<ol class="steps mt-5">
<li><b>Priority:</b> whose job goes first, and who decides?</li>
<li><b>Maximum job length:</b> and what happens when it's reached?</li>
<li><b>Checkpointing:</b> what must every job save, and how often?</li>
<li><b>HPO sweeps:</b> how are they capped?</li>
</ol>

</div>
<div>

<div class="text-sm"><b>10 min</b> writing at your table, <b>5 min</b> comparing across tables.</div>

<div class="small mt-5">Use the scheduler's words: queue, priority, quota, fair share, preemption, checkpoint.</div>

<div class="small mt-5">Then: which of your rules could a scheduler enforce, and which only work if people agree to them?</div>

</div>
</div>

<!--
Comparing: ask two tables with different answers on HPO caps to explain. Common answers: production > deadlines > exploration; 24 h max with checkpoints; HPO limited to 2 GPUs and only overnight.
The final question is the point: some rules are configuration, some are culture.
-->

---
layout: center
class: text-center
---

<div class="kicker">15:20–15:50 · If time allows</div>

# Automate: continuous ML

<p class="lede">The same checks, every time, for every change</p>

<!--
FALLBACK if running late: give the lecture part (CI/CD/CML, gate chain, holdout set, maturity), then do steps 3 and 4 of the hands-on as an instructor demo. The hands-on moves to the take-home. Keep 10 minutes for the wrap-up no matter what.
-->

---
class: px-12 py-9
---

<div class="kicker">Automate · Three kinds of continuous</div>

# CI, CD, and the one that is specific to ML

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="col">
<span class="tag">CI</span>
<h4>Continuous integration</h4>
<p class="text-sm">Does the code still work after this change? Tests run automatically on every change.</p>
<div class="small mt-3">Any software</div>
</div>
<div class="col">
<span class="tag">CD</span>
<h4>Continuous delivery</h4>
<p class="text-sm">Can this change reach users safely? Build, package and deploy automatically.</p>
<div class="small mt-3">Depends on the application</div>
</div>
<div class="col">
<span class="tag solid">CML</span>
<h4>Continuous ML</h4>
<p class="text-sm">When data or code changes, retrain, evaluate and only promote what is <b>better</b>.</p>
<div class="small mt-3">Specific to ML</div>
</div>
</div>

<div class="callout mt-8 text-sm">A retraining trigger from Module 3 ("drift detected", "batch landed") is just <b>another event</b> that starts the same pipeline. A retrained model goes through the same gates.</div>

<!--
~8 min lecture in total. From DTU day6's three-column slide.
-->

---
class: px-12 py-9
---

<div class="kicker">Automate · The runner doesn't matter</div>

# <code>make check</code> is what any CI runner executes

<div class="grid grid-cols-3 gap-6 mt-6">
<div>

#### GitHub Actions

```yaml
on: [push]
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: make check
```

</div>
<div>

#### Gitea Actions (self-hosted)

```yaml
# .gitea/workflows/check.yaml
on: [push]
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: make check
```

</div>
<div>

#### Jenkins

```groovy
pipeline {
  agent any
  stages {
    stage('check') {
      steps { sh 'make check' }
    }
  }
}
```

</div>
</div>

<div class="callout mt-5 text-sm">Keep the logic in the repo (<code>make check</code>), keep the runner file thin. Then switching runners is an afternoon, not a project.</div>

<!--
Syntax slide only: we don't run a CI server in the exercise. Gitea Actions is a near copy of GitHub Actions syntax and runs on-prem; Jenkins is what many enclaves already have.
-->

---
class: px-12 py-9
---

<div class="kicker">Automate · The gate chain</div>

# Every candidate model passes the same gates

<div class="chain mt-8">
<div class="g"><b>Unit tests</b><span>does the code work?</span></div>
<div class="a">→</div>
<div class="g"><b>Data contract</b><span>is the data what we expect?</span></div>
<div class="a">→</div>
<div class="g"><b>Smoke-train</b><span>does training run end to end?</span></div>
<div class="a">→</div>
<div class="g q"><b>Quality gate</b><span>is it at least as good as production, on the holdout set?</span></div>
<div class="a">→</div>
<div class="g p"><b>Promote</b><span>move the <code>@production</code> alias</span></div>
</div>

<div class="grid grid-cols-2 gap-8 mt-8">
<div v-click class="callout text-sm"><b>1 minute, with your neighbour:</b> you just trained a new model version in CI. What is the first sanity check, before it goes near the registry?</div>
<div v-click class="callout text-sm"><b>1 minute:</b> all unit tests pass, but accuracy dropped from 95% to 40%. Should the build fail? How would you test for it?</div>
</div>

<style>
.chain { display: flex; align-items: stretch; gap: 6px; }
.chain .g { flex: 1; border-top: 2px solid var(--ink); background: #fff; padding: 0.4rem 0.5rem; font-size: 0.78rem; display: flex; flex-direction: column; }
.chain .g span { color: var(--muted); font-size: 0.72rem; margin-top: 0.15rem; }
.chain .g.q { border-top-color: var(--dtu); background: #f7e9e9; }
.chain .g.p { background: var(--tint); }
.chain .a { align-self: center; color: var(--dtu); font-weight: 700; }
</style>

<!--
The two prompts are DTU day6 exercises 2 and 3, as 1-minute prompts to the room. Answers: (1) a smoke test: load it, predict on a few known images, check shape and range. (2) Yes: that is exactly the quality gate.
-->

---
class: px-12 py-9
---

<div class="kicker">Automate · The yardstick</div>

# Why can't we just compare the logged numbers?

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-6">
<div>

<div>The gold test split is derived from <b>all landed batches</b>. Land batch 7, and the test set changes too.</div>

<div class="mt-3">So "the old model had 74%, the new one has 76%" compares two different exams.</div>

<div class="callout mt-6"><b>Holdout set:</b> fixed, labelled, never trained on, never changes. Here: <b>batch 11</b>. It never lands; its hash is recorded in lineage.</div>

</div>
<div>

| Model version | Data | Logged test acc. | Holdout acc. |
|---|---|---|---|
| v3 (production) | batches 1–6 | 74.1% | 72.8% |
| v4 (candidate) | batches 1–7 | 76.0% | 73.4% |

<div class="small mt-2">Illustrative numbers. Only the last column compares like with like.</div>

</div>
</div>

<!--
The holdout set exists because data versions change the test set. This is the lecture point the design wanted: "why can't we just compare the logged numbers?" Ask it as a question first.

Measured seed noise on the holdout set (default config, batches 1–3 + 7, seeds 1–6): 71.8–76.3%, sd about 1.6 pp. The colleague's bug lands at 65.8–69.1%. Hence the gate's default tolerance of 0.02: about one seed-sd. Honest retrains can still fail at the extremes. That is the take-home question about choosing a tolerance.
-->

---
class: px-12 py-9
---

<div class="kicker">Automate · Where are you?</div>

# A maturity self-assessment for your table

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-5">
<div>

<div class="mt-1"><span class="tag solid">Level 0</span> <b>Manual.</b> Training and deployment by hand, rarely.</div>
<div class="mt-3"><span class="tag solid">Level 1</span> <b>Automated training pipeline.</b> New data triggers a retrain that passes a gate.</div>
<div class="mt-3"><span class="tag solid">Level 2</span> <b>Automated CI/CD of the pipeline itself.</b> Code changes are tested, built and released safely.</div>

<div class="mt-6 text-sm">Tick what your team has today:</div>
<div class="grid grid-cols-2 gap-x-5 gap-y-1 text-sm mt-2">
<div>☐ every run has lineage</div>
<div>☐ a fixed holdout set</div>
<div>☐ tests run on every change</div>
<div>☐ a quality gate before promotion</div>
<div>☐ production is monitored</div>
<div>☐ retraining is one command</div>
</div>

</div>
<div>

<div class="callout">Most teams start at level 0. The goal is not a level. It is <b>knowing which missing box hurts most</b>.</div>

<div class="small mt-5">Keep your answers: you need them in the wrap-up.</div>

</div>
</div>

<div class="footline">[9] Google Cloud, <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>.</div>

<!--
Same levels as yesterday's maturity slide in Module 1, now with a checklist. Each table ticks quietly (1 min); the wrap-up asks for one box to work on first.
-->

---
class: px-12 py-9
---

<div class="kicker">Automate · Hands-on · 20 min</div>

# A quality gate, a new batch, and a bad commit

<div class="grid grid-cols-[1.25fr_1fr] gap-8 mt-5">
<div>

<ol class="steps">
<li><code>make check</code>: everything passes, except the missing quality gate.</li>
<li><b>Write the gate</b> (about 5 lines): evaluate the candidate and <code>@production</code> on the holdout set. Fail unless candidate ≥ production − tolerance.</li>
<li><code>make land BATCH=7 && make retrain</code>: data → train → check → register → promote if green. Lineage shows batch 7.</li>
<li><b>A colleague's change:</b> apply <code>colleague-change.patch</code> with <code>patch -p1</code>, then <code>make retrain</code>. Watch the gate go red and production stay where it was.</li>
</ol>

</div>
<div>

<div class="callout text-sm">Promotion moves the <code>@production</code> alias in the registry. With Compose down, the <code>/predict</code> service isn't running. In real life it would pick up the new version on its next reload.</div>

<div class="small mt-5">Instructions: <code>4-scalability/hands-on-2-automate.md</code>. Stuck? <code>../solution/triage/gate.py</code> has our gate.</div>

</div>
</div>

<!--
Step 4 is the payoff: a change that looks harmless (it passes the unit tests) is caught by the gate, and production is untouched. Ask a pair to read out the gate's output.
4-scalability/solution has the solution.
-->

---
class: px-12 py-9
---

<div class="kicker">Automate · The loop is closed</div>

# The loop is closed, and nobody copies files

<div class="grid grid-cols-[1fr_1.15fr] gap-8 mt-3 items-center">
<div class="flex justify-center"><LifecycleRing :size="330" :highlight="['Data', 'Experiment', 'Train', 'Evaluate', 'Package', 'Deploy', 'Monitor', 'Feedback']" center="closed loop" /></div>
<div>

<ul>
<li><b>Monitor</b> notices drift or new labels (Module 3).</li>
<li><b>Feedback</b> becomes a new batch in <b>Data</b> (Module 2).</li>
<li>A trigger runs the pipeline: <b>Train</b>, <b>Evaluate</b> on the holdout set.</li>
<li>Only a model version that passes the gate is promoted to <b>Deploy</b>.</li>
</ul>

<div class="callout mt-5 text-sm">Automation is the answer to the "more change" axis: people decide what the gates are, machines apply them every time.</div>

</div>
</div>

<!--
~2 min. Light the whole ring.
-->

---
layout: center
class: text-center
---

<div class="kicker">15:50–16:00</div>

# Workshop wrap-up

---
class: px-12 py-9
---

<div class="kicker">Wrap-up</div>

# Two days on one ring

<p class="lede">Understand → Reproduce → Observe → Scale → Automate</p>

<div class="grid grid-cols-[1fr_1.3fr] gap-8 mt-4 items-center">
<div class="flex justify-center"><LifecycleRing :size="320" :highlight="['Data', 'Experiment', 'Train', 'Evaluate', 'Package', 'Deploy', 'Monitor', 'Feedback']" center="build better, then more" /></div>
<div>

<div class="prog">
<div><span class="tag">Module 1</span> <b>Understand.</b> A shared vocabulary, and ML as a loop.</div>
<div><span class="tag">Module 2</span> <b>Reproduce.</b> Code + data + config + environment + randomness, recorded as lineage.</div>
<div><span class="tag">Module 3</span> <b>Observe.</b> Four monitoring layers, and a signal → action ladder.</div>
<div><span class="tag">Module 4</span> <b>Scale.</b> Four axes, each with its own bottleneck.</div>
<div><span class="tag solid">Module 4</span> <b>Automate.</b> The same gates, every time.</div>
</div>

</div>
</div>

<style>
.prog > div { border-top: 1px solid var(--line); padding: 0.4rem 0; font-size: 0.88rem; }
</style>

<!--
Walk it once, quickly. Point at the motto: day 1 made it better, day 2 made more of it.
-->

---
class: px-12 py-9
---

<div class="kicker">Wrap-up · Back to yesterday morning</div>

# Would you write the same definition today?

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>1 · The post-its</h4>
<p>Yesterday at 09:40 you each wrote what MLOps means. Look at the board. <b>What would you change?</b></p>
</div>
<div class="col">
<h4>2 · One thing, first</h4>
<p>Each table names <b>one thing to take home and do first</b>. Use your maturity checklist: which missing box hurts most?</p>
</div>
</div>

<div class="callout mt-8 text-sm">Not "adopt MLOps". One concrete thing, such as "record the data version for every model we train" or "a fixed holdout set before the next retrain".</div>

<!--
3 min for the post-its, 4 min for one answer per table (go round quickly). Co-teacher records the tables' "one thing" answers.
-->

---
class: px-12 py-9
---

<div class="kicker">Wrap-up · After today</div>

# Take home

<div class="grid grid-cols-2 gap-10 mt-6">
<div class="col">
<span class="tag">Optional take-home · Module 4</span>
<h4>Scale and automate further</h4>
<ol class="text-sm mt-1">
<li><b>Pruning:</b> stop bad trials early. How many trials does it save?</li>
<li><b>Continuous loop:</b> land batches 8, 9, 10, retrain through the gate each time, plot holdout accuracy against data version.</li>
<li><b>Quantisation:</b> size, latency and holdout accuracy before and after. Does it pass the gate?</li>
<li><b>CPU DDP</b> with <code>torchrun</code>: show it isn't faster on 4 shared vCPUs, and explain why.</li>
</ol>
<div class="small mt-2"><code>4-scalability/take-home.md</code></div>
</div>
<div class="col">
<span class="tag">Everything else</span>
<h4>The repo is yours</h4>
<p class="text-sm">All four decks as PDFs in <code>handouts/</code>, the vocabulary sheet, and an optional take-home for every module in its folder.</p>
</div>
</div>

---
layout: center
class: text-center
---

# Thank you

<p class="lede">Build something better before building more.</p>

---
class: px-12 py-9
---

<div class="kicker">Module 4 · Sources</div>

# Sources

<ul class="text-xs sources mt-4">
<li>[1] Knuth, D. E. <i>Structured Programming with go to Statements</i>. ACM Computing Surveys 6(4), 1974.</li>
<li>[2] Bergstra, J. &amp; Bengio, Y. <i>Random Search for Hyper-Parameter Optimization</i>. JMLR 13, 2012.</li>
<li>[3] Akiba, T., Sano, S., Yanase, T., Ohta, T. &amp; Koyama, M. <i>Optuna: A Next-generation Hyperparameter Optimization Framework</i>. KDD 2019.</li>
<li>[4] Micikevicius, P. et al. <i>Mixed Precision Training</i>. ICLR 2018.</li>
<li>[5] Jacob, B. et al. <i>Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference</i>. CVPR 2018.</li>
<li>[6] Li, S. et al. <i>PyTorch Distributed: Experiences on Accelerating Data Parallel Training</i>. VLDB 2020.</li>
<li>[7] Zhao, Y. et al. <i>PyTorch FSDP: Experiences on Scaling Fully Sharded Data Parallel</i>. VLDB 2023.</li>
<li>[8] Cawley, G. C. &amp; Talbot, N. L. C. <i>On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation</i>. JMLR 11, 2010.</li>
<li>[9] Google Cloud. <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>. Cloud Architecture Center.</li>
<li>[10] Detlefsen, N. S. <i>02476 Machine Learning Operations</i>, DTU: lectures on continuous integration, cloud and scaling applications.</li>
<li>[11] VPS measurements: <code>vps-benchmark-results.txt</code> (participant VPS, 16 Nov 2026).</li>
</ul>

<style>
.sources { list-style: none; padding-left: 0; }
.sources li { margin-bottom: 0.45rem; padding-left: 0; }
</style>
