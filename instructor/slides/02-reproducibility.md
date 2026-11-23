---
theme: default
title: "Module 2: Reproducibility"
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

<div class="kicker">MLOps Workshop · Day 1 · Better</div>

# Module 2: Reproducibility

<p class="lede">Can somebody else reproduce what we did, and tell where a result came from?</p>

<div class="flex justify-center mt-6"><img src="/img/title-versioning.png" alt="Versioning code and data" style="max-height: 250px; max-width: 80%" /></div>

<div class="footline">Build something better before building more.</div>

<!--
First module on the participant VPS. If people didn't log in over lunch, they do it during lecture 1. The co-teacher checks that the ThinLinc login page loads.
-->

---
class: px-12 py-9
---

<div class="kicker">Module 2 · This afternoon</div>

# From "it worked once" to "anyone can rebuild it"

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div>

| | |
|---|---|
| 13:00 | **Post-it:** what "reproducible" means to you |
| 13:05 | **Lecture:** what makes a result reproducible |
| 13:40 | **Hands-on:** the reproducibility ladder |
| 14:30 | *Break* |
| 14:45 | **Lecture:** tracking and lineage |
| 15:15 | **Hands-on:** where did this model come from? |
| 15:50 | **Wrap-up** |

</div>
<div>

#### The goal of this module

<div class="mt-2">Pin down <b>everything</b> that went into a result, so that someone else can get it again, and so that anyone can tell <b>where a model came from</b>.</div>

<div class="callout mt-5">Both hands-on exercises run on your participant VPS, in pairs. Your partner is the "someone else".</div>

<div class="small mt-5">Today: <b>Better</b>. Understand → <b>Reproduce</b>.<br>Tomorrow: <b>More</b>. Observe → Scale → Automate.</div>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Module 2 · Before we start · 5 min</div>

# Your definition, on a post-it

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-8 items-center">
<div>

<p style="font-size: 1.3rem">"Reproducible means …"</p>

<ul class="mt-6">
<li>One sentence, your own words</li>
<li>Alone and in silence. Don't compare yet</li>
<li>Think of your own work: what would have to be true?</li>
<li>Done? Stick it on the board, anywhere</li>
</ul>

</div>
<div class="postit">Reproducible means …</div>
</div>

<style>
.postit {
  background: #fde68a; width: 220px; height: 200px; transform: rotate(-3deg);
  box-shadow: 0 6px 14px rgba(0,0,0,0.12); padding: 1.2rem; font-size: 1.1rem; font-style: italic; color: #555;
}
</style>

<!--
Same setup as the MLOps post-it this morning. Hand out post-its and markers before showing this slide. Set a 5-minute timer.
No clustering by the room: people stick their post-it up, unsorted, and sit down. I cluster them during the ladder hands-on and show the result in the wrap-up.
-->

---
class: px-12 py-9
---

<div class="kicker">Module 2 · Where we are</div>

# The Development half of the ring

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-center">
<div>

This morning's game dealt every table this card:

<div class="callout mt-3"><b>Which model was that?</b> In March the model hit 91%. Today nobody can rebuild it: the training subset, the seed and the learning rate were never written down.</div>

<div class="mt-4">Its neighbours in the deck:</div>

- **Works on my laptop**: a newer library on a colleague's machine, 74% instead of 89%
- **Too good to be true**: tiles from the same scene in both training and test
- **Renamed folder**: a class silently disappears from training

<div class="mt-3">All four happen in <b>Data → Experiment → Train → Evaluate</b>.</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="330" half="dev" center="EuroSAT triage" /></div>
</div>

<!--
Callback to the failure-mode game. Ask the room: where did your table put "Which model was that?" Most put it on Experiment or Train. This module is about the whole Development half.
-->

---
layout: center
class: text-center
---

<div class="kicker">13:05–13:40 · Lecture 1</div>

# What makes a result reproducible?

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Words</div>

# Same person, or someone else?

<div class="grid grid-cols-2 gap-8 mt-6">
<div class="col">
<span class="tag">Repeatability</span>
<h4>Same person, same setup</h4>
<div class="mt-1">You run it again on your machine and get the same result.</div>
<div class="small mt-3">The minimum. Needed for debugging: if a rerun gives a different number, you can't tell whether your change did anything.</div>
</div>
<div class="col">
<span class="tag solid">Reproducibility</span>
<h4>Someone else, from what you handed over</h4>
<div class="mt-1">Another person, using <b>only</b> what you handed over, gets the same result <b>within a stated tolerance</b>.</div>
<div class="small mt-3">What an organisation needs: people leave, machines change, and results are questioned months later.</div>
</div>
</div>

<div class="grid grid-cols-2 gap-8 mt-8">
<div class="col">
<span class="tag">Provenance</span>
<div>The <b>question</b>: where did this result come from? Which code, data, configuration, environment and randomness?</div>
</div>
<div class="col">
<span class="tag">Lineage</span>
<div>The <b>recorded links</b> that answer it, from a model version back to everything that made it. That's lecture 2.</div>
</div>
</div>

<!--
Vocabulary sheet terms: Repeatability, Reproducibility, Provenance, Lineage. "Within a stated tolerance" matters: we come back to it under randomness.
Avoid "replicability"; the literature uses it in conflicting ways.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Why bother</div>

# Why an organisation needs reproducibility

<div class="grid grid-cols-2 gap-x-10 gap-y-6 mt-6">
<div class="col">
<h4>Knowledge stays when people leave</h4>
<div class="small">If only one person can rebuild a model, the model leaves with them.</div>
</div>
<div class="col">
<h4>Accountability</h4>
<div class="small">When a prediction is questioned, you can show what produced it and check the claim before anyone acts on it.</div>
</div>
<div class="col">
<h4>Compliance and audit</h4>
<div class="small">The documentation exists because the process produced it, not because someone wrote it up afterwards.</div>
</div>
<div class="col">
<h4>Real improvement</h4>
<div class="small">Did the new model get better, or did it get a luckier seed? Without repeatable runs you can't tell.</div>
</div>
</div>

<div class="footline">[1] DTU course 02476 <i>Machine Learning Operations</i>, day 3: the industry perspective.</div>

<!--
Reused from DTU day 3, minus the research-crisis material. Ask: which of these four bites hardest in your organisation?
-->

---
layout: center
class: px-16
---

<div class="kicker text-center">Lecture 1 · The backbone of this module</div>

<div class="equation mt-4">
<span class="res">result</span> <span class="op">=</span>
<span v-click="1">code</span> <span class="op" v-click="2">+</span> <span v-click="2">data</span> <span class="op" v-click="3">+</span> <span v-click="3">config</span> <span class="op" v-click="4">+</span> <span v-click="4">environment</span> <span class="op" v-click="5">+</span> <span v-click="5">randomness</span> <span class="op" v-click="6">+</span> <span v-click="6">context</span>
</div>

<div class="text-center mt-10 lede" v-click="7">Change any term and you may get a different result.<br>Reproducibility means pinning down every term, and recording which value each one had.</div>

<style>
.equation { font-size: 1.4rem; white-space: nowrap; font-weight: 700; letter-spacing: -0.01em; text-align: center; line-height: 1.6; }
.equation .res { color: var(--dtu); }
.equation .op { color: var(--muted); font-weight: 400; margin: 0 0.25rem; }
</style>

<!--
Build it term by term. The next six slides take one term each: what goes wrong on EuroSAT, and the capability that pins it down. The tool we use today is one implementation of that capability.
-->

---
class: px-12 py-9
---

<div class="kicker">The equation · 1 of 6</div>

# Code

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div class="col">
<span class="tag">What goes wrong</span>

"The good model was trained with the version on my laptop on Tuesday, before I fixed the augmentation. Or after?"

<div class="small mt-3">Code that isn't committed has no name. A commit that isn't recorded with the result is just as lost.</div>
</div>
<div class="col">
<span class="tag solid">Capability</span>

**Version control**, and the commit **recorded with every run**, plus a "dirty" flag when there were uncommitted changes.

<div class="small mt-3">Today: Git, and the commit as a lineage tag.</div>
</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">The equation · 2 of 6</div>

# Data

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-5">
<div class="col">
<span class="tag">What goes wrong</span>

- The training folder is "whatever was on the share that day"
- A broken tile is silently skipped, an odd-sized one silently resized
- The split is reshuffled on every run, so test tiles leak into training (*Too good to be true*)
- New imagery keeps arriving: which deliveries did this model see?
</div>
<div class="col">
<span class="tag solid">Capability</span>

**Immutable raw data plus a versioned pipeline.**

<div class="medallion mt-3">
<div><b>Bronze</b><span>exactly as it arrived, in batches, never modified, md5 per batch</span></div>
<div class="arrow">→</div>
<div><b>Silver</b><span>validated: unreadable and wrong-sized images rejected</span></div>
<div class="arrow">→</div>
<div><b>Gold</b><span>the deterministic train / val / test split</span></div>
</div>

<div class="callout mt-4 text-sm"><b>Data version</b> = which bronze batches (by hash) + the pipeline commit. Silver and gold can always be rebuilt from those two, so they are never stored as versions.</div>
</div>
</div>

<style>
.medallion { display: flex; align-items: stretch; gap: 0.4rem; }
.medallion > div:not(.arrow) { flex: 1; border-top: 2px solid var(--ink); padding-top: 0.3rem; font-size: 0.78rem; display: flex; flex-direction: column; }
.medallion b { font-size: 0.9rem; }
.medallion span { color: var(--muted); }
.medallion .arrow { color: var(--dtu); font-weight: 700; align-self: center; }
</style>

<!--
The medallion names (bronze/silver/gold) are from data engineering; they're on the vocabulary sheet. DVC is another implementation of the same capability (next-but-one slide on tools). We chose the medallion pattern because the data arrives as a stream, and because it needs no extra tool.
-->

---
class: px-12 py-9
---

<div class="kicker">The equation · 2 of 6 · Data, in our project</div>

# Data arrives as a stream of batches

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-5">
<div>

EuroSAT has been split into **11 deliveries** of about 2,450 tiles each, waiting in an offline inbox on your VPS.

```bash
make batches          # what has landed, what is waiting
make land BATCH=3     # copy into bronze, read-only, add to the manifest
make data             # verify bronze → silver → gold → data check
```

<div class="small mt-3">Batches 1–2 have landed already. Batch 3 lands this afternoon. Tomorrow more arrive, and some of them are not like the others.</div>

</div>
<div>

<ol class="steps">
<li><b>Append-only:</b> a batch never changes after it has landed</li>
<li><b>Verified:</b> every batch's md5 is checked against the manifest before anything is built from it</li>
<li><b>Rebuildable:</b> <code>make data BATCHES=1,2</code> gives the gold of any earlier data version</li>
<li><b>One batch is never trained on:</b> batch 11 is kept back for Module 4</li>
</ol>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">The equation · 3 of 6</div>

# Config

<div class="grid grid-cols-3 gap-6 mt-6">
<div class="col">
<h4>Constants in the script</h4>
<div class="small mt-1"><b>+</b> easy to write<br><b>−</b> every experiment is a code edit<br><b>−</b> old values are only in the Git history, if they were committed</div>
</div>
<div class="col">
<h4>Command-line flags</h4>
<div class="small mt-1"><b>+</b> easy to change<br><b>−</b> the value lives in someone's shell history<br><b>−</b> it's up to the user to save it</div>
</div>
<div class="col">
<h4>Config file, logged with the run</h4>
<div class="small mt-1"><b>+</b> one place for every knob<br><b>+</b> saved with every run, overrides included<br><b>+</b> under version control</div>
</div>
</div>

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-7">
<div>

```yaml
# configs/train.yaml
seed: 42
threads: 4
model: {width: 32, dropout: 0.0}
train: {epochs: 5, batch_size: 128, lr: 0.002}
```

</div>
<div class="small">

Today: YAML loaded into a Python dataclass, with `train.lr=0.01` overrides.

**Hydra** does the same with composition and multiruns. Reach for it when one file stops being enough.

</div>
</div>

<!--
Reused from DTU day 3 "reproducibility level 1". The card "Which model was that?" is a config problem: the learning rate was never written down.
-->

---
class: px-12 py-9
---

<div class="kicker">The equation · 4 of 6</div>

# Environment

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5">
<div class="col">
<span class="tag">What goes wrong</span>

`pip install torch` today and in six months installs different versions, and they behave differently (*Works on my laptop*).

Below Python sit the OS, the system libraries, the Python build and the hardware.
</div>
<div class="col">
<span class="tag solid">Capability</span>

A **lock file**: the exact version and hash of every package, so the environment can be rebuilt.

In an air gap it is rebuilt from an internal mirror or cache:

```bash
uv lock            # pin exact versions + hashes
uv sync --offline  # rebuild with no network
```
</div>
</div>

<div class="small mt-5">Implementations: uv, Poetry, pip-tools, conda-lock. Today: one uv project with one <code>uv.lock</code> for all four modules.</div>

---
class: px-12 py-9
---

<div class="kicker">The equation · 4 of 6 · Environment</div>

# A hierarchy: easy to ship vs. reproducible

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-5 items-center">
<div>

<div class="ladder">
<div class="rung r3"><b>3 · Container image</b><span>OS + libraries + Python + packages + code. Pins nearly everything except the hardware.</span></div>
<div class="rung r2"><b>2 · Dependency lock</b><span>exact packages and hashes; the OS and Python can still differ</span></div>
<div class="rung r1"><b>1 · Config, data and runnable code</b><span>the minimum to hand over</span></div>
</div>

</div>
<div>

<div class="col">
<h4>Higher up</h4>
<div class="small">more reproducible, but heavier to build, ship, store and scan before it enters an enclave</div>
</div>
<div class="col mt-5">
<h4>Lower down</h4>
<div class="small">easy to ship, but more is left to the receiving machine</div>
</div>

<div class="callout mt-5 text-sm">Containers are the take-home today. Tomorrow they come back as the unit of deployment (Module 3) and of scheduling (Module 4).</div>

</div>
</div>

<style>
.ladder { display: flex; flex-direction: column; gap: 0.5rem; }
.rung { border-left: 4px solid var(--dtu); background: var(--tint); padding: 0.5rem 0.8rem; display: flex; flex-direction: column; }
.rung span { font-size: 0.8rem; color: var(--muted); }
.rung.r3 { margin-left: 0; }
.rung.r2 { margin-left: 1.5rem; }
.rung.r1 { margin-left: 3rem; }
</style>

<!--
DTU day 3's "hierarchy of reproducibility". The VM step is left out: a container is enough for our purposes. The point is the trade-off, not that everyone must always ship containers.
-->

---
class: px-12 py-9
---

<div class="kicker">The equation · 5 of 6</div>

# Randomness

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5">
<div class="col">
<span class="tag">Where it hides in one training script</span>

- the **split** of the data into train and test
- the **initial weights**
- the **shuffle** order of every epoch
- **augmentation** (a random flip)
- **parallel arithmetic**: the thread count changes the order of floating-point sums
</div>
<div class="col">
<span class="tag solid">Capability</span>

Seed every generator, fix the thread count, and ask the framework to fail loudly on non-deterministic operations:

```python
random.seed(cfg.seed)
np.random.seed(cfg.seed)
torch.manual_seed(cfg.seed)
torch.set_num_threads(cfg.threads)
torch.use_deterministic_algorithms(True)
```
</div>
</div>

<div class="small mt-4">Seeding gives <b>repeatability</b>. It doesn't, by itself, give the same result on someone else's machine.</div>

---
class: px-12 py-9
---

<div class="kicker">The equation · 5 of 6 · Randomness</div>

# Why "bit-identical everywhere" is hard

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div>

```python
>>> (0.1 + 0.2) + 0.3
0.6000000000000001
>>> 0.1 + (0.2 + 0.3)
0.6
```

Floating-point addition is **not associative**. Anything that changes the order of a sum changes the last bits, and training amplifies them over thousands of steps:

- a different number of threads
- a different CPU instruction set (AVX2 vs. AVX-512)
- a different BLAS or framework version
- GPUs: non-deterministic kernels by default
</div>
<div>

<div class="callout">The practical goal is <b>reproducible within a stated tolerance</b>: <i>"the same gold data, and test accuracy within ±0.5 percentage points"</i>.</div>

<div class="mt-5 small">On one machine, our training script with fixed seeds and 4 threads gives <b>bit-identical</b> runs, also inside a container. With 1 thread instead of 4, the numbers move in the third decimal place.</div>

<div class="mt-4 small">State the tolerance <b>before</b> you compare, not after.</div>
</div>
</div>

<!--
The partner check in hands-on 1 uses ±0.5 pp. Whether two participant VPSs give bit-identical results is something we find out together in rung 5: it depends on which CPU each VPS landed on.
-->

---
class: px-12 py-9
---

<div class="kicker">The equation · 6 of 6</div>

# Context

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div class="col">
<span class="tag">What goes wrong</span>

Everything that isn't in any file:

- **why** the run was made, and which question it answered
- what was tried and **discarded**, and why
- **who** ran it, when, and on which machine
- what the labels **meant** at the time
</div>
<div class="col">
<span class="tag solid">Capability</span>

**Experiment tracking**: every run recorded automatically with its parameters, metrics, artifacts and lineage, plus a few deliberate words by hand.

<div class="small mt-3">The hardest term to pin down, and the subject of lecture 2.</div>
</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Reproducibility is not binary</div>

# A ladder, not a switch

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-5">
<div>

<ol class="steps">
<li><b>Randomness:</b> seeded, fixed thread count → <i>repeatable</i></li>
<li><b>Config:</b> every knob in one file</li>
<li><b>Environment:</b> locked, rebuildable offline</li>
<li><b>Data:</b> verified bronze, validated silver, deterministic gold</li>
<li><b>Someone else</b> rebuilds it from a clean checkout → <i>reproducible</i></li>
</ol>

</div>
<div>

Each rung pins down one more term of the equation. You decide how high a given result needs to go:

<div class="small mt-3">a quick exploration → rung 1<br>a model someone else will build on → rung 5<br>a model whose predictions are acted on → rung 5 + lineage + a container</div>

<div class="callout mt-5 text-sm">Pinned isn't the same as <b>correct</b>. Testing the code and the data (<code>make check</code>) comes back in Module 4, "Automate".</div>

</div>
</div>

<!--
"Reproducibility is not binary" is the DTU day 3 slide. The five rungs are exactly hands-on 1.
-->

---
layout: center
class: text-center
---

<div class="kicker">13:40–14:30 · Hands-on 1</div>

# The reproducibility ladder

<div class="lede mt-3">In pairs, each on your own VPS · <code>2-reproducibility/hands-on-1-ladder.md</code></div>

---
class: px-12 py-9
---

<div class="kicker">Hands-on 1 · The ladder</div>

# You inherit a project that "works on my machine"

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-4">
<div>

```bash
cd ~/mlops-workshop/2-reproducibility/1-ladder
make train      # twice: two different numbers
```

<div class="small mt-3">Unpinned dependencies, hard-coded paths, hyperparameters in the code, no seeds, data from "wherever".</div>

<div class="callout mt-4 text-sm">Stuck on a gap? Ask your partner, us, or the VS Code AI extension. The point is the ladder, not the typing.</div>

</div>
<div>

| Time | Rung | Term pinned |
|---|---|---|
| 13:40 | Setup, first VPS login | |
| 13:45 | 1 · seed it | randomness |
| 13:53 | 2 · YAML → dataclass | config |
| 14:01 | 3 · lock it, rebuild offline | environment |
| 14:08 | 4 · fill the data pipeline's 3 gaps | data |
| 14:23 | 5 · partner check | all of it |

<div class="small mt-2">Stretch: a Docker image for training.</div>

</div>
</div>

<!--
Call the rungs on the clock. If a pair falls behind, they jump ahead with `cd ../2-lineage` (the ladder, solved) and do the partner check from there.
-->

---
class: px-12 py-9
---

<div class="kicker">Hands-on 1 · Rung 4</div>

# Three gaps in the data pipeline

<div class="grid grid-cols-3 gap-6 mt-6">
<div class="col">
<span class="tag">(a) bronze.py</span>
<h4>Verify</h4>
<div class="small">Check every landed batch's md5 against the manifest. <b>Refuse</b> on a mismatch.</div>
<div class="small mt-3">Test it on a tampered copy: <code>make data BRONZE=/tmp/tampered</code></div>
</div>
<div class="col">
<span class="tag">(b) silver.py</span>
<h4>Validate</h4>
<div class="small">Reject images that aren't 64 × 64 × 3. Batch 2 contains one, planted.</div>
<div class="small mt-3">The old script silently resized it. Which is worse?</div>
</div>
<div class="col">
<span class="tag">(c) gold.py</span>
<h4>Split deterministically</h4>
<div class="small">Sort the files, then shuffle with a seeded generator.</div>
<div class="small mt-3"><code>make data</code> twice → the same gold sha256.</div>
</div>
</div>

<div class="callout mt-8">About 10 lines in total. Then point <code>train.py</code> at gold: <code>load_gold("train")</code>.</div>

---
class: px-12 py-9
---

<div class="kicker">Hands-on 1 · Rung 5</div>

# The partner check

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-5">
<div>

Swap seats. On your partner's VPS, from **only** what they committed:

```bash
cd /tmp && rm -rf check
git clone ~/mlops-workshop check && cd check/2-reproducibility/1-ladder
uv sync --offline && make data && make train
```

</div>
<div>

#### Pass

<ol class="steps mt-2">
<li>Identical <b>gold sha256</b></li>
<li><b>Test accuracy</b> within <b>±0.5 pp</b></li>
</ol>

<div class="callout mt-4 text-sm">Reference for batches 1–2:<br>gold sha256 <code>188fff1a…</code> · 54.5% after 2 epochs</div>

<div class="small mt-4">Didn't pass? Find the term that leaked: an uncommitted file, a hard-coded path, a different split…</div>

</div>
</div>

<!--
Before 14:30, ask for a show of hands: who got identical gold? Who got bit-identical accuracy across the two VPSs? That answers whether the tolerance could be tightened on this hardware.
At the break: everyone commits their own work, then moves to `cd ../2-lineage`.
-->

---
layout: center
class: text-center
---

<div class="kicker">14:30–14:45</div>

# Break

<div class="lede mt-3">Before you go: <code>git add -A && git commit -m "My ladder"</code>, then <code>cd ../2-lineage</code></div>

---
layout: center
class: text-center
---

<div class="kicker">14:45–15:15 · Lecture 2</div>

# Tracking and lineage

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · The question</div>

# A prediction from six months ago is questioned

<div class="grid grid-cols-[1.1fr_1fr] gap-10 mt-5">
<div>

In May, a tile was triaged as **Industrial** and an analyst acted on it. Now someone asks why.

<ol class="steps mt-4">
<li>Which <b>model version</b> made the prediction?</li>
<li>Which <b>run</b> produced that model version?</li>
<li>Which <b>code</b>, <b>data version</b>, <b>config</b> and <b>environment</b> went into that run?</li>
<li>Can we <b>rebuild</b> it, and get the same answer for that tile?</li>
</ol>

</div>
<div>

<div class="callout">This was prompt E this morning. The tables listed what they would need. Lineage is that list, <b>recorded automatically at the moment it happens</b>.</div>

<div class="small mt-5">Written up afterwards, it is a reconstruction. Recorded when it happens, it is evidence.</div>

</div>
</div>

<!--
Ask a table that had prompt E to read out their list. It usually matches the lineage chain on the next-but-one slide.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Tracking, tool-agnostic</div>

# Experiments, runs, and what a run records

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-5">
<div>

<div class="col">
<span class="tag">Experiment</span>
<div>A named group of runs that answer one question: "which learning rate works on the gold layer?"</div>
</div>
<div class="col mt-5">
<span class="tag solid">Run</span>
<div>One execution of training with a fixed configuration, data version and code version.</div>
</div>

</div>
<div>

| A run records | Example |
|---|---|
| **Parameters**: what went in | `train.lr = 0.002`, `model.width = 32` |
| **Metrics**: what came out, over time | `val_acc` per epoch, `test_acc` |
| **Artifacts**: files it produced | the model, the effective config |
| **Tags**: lineage and context | `git.commit`, `data.batches`, … |

<div class="small mt-4">Every tracker has these four, under slightly different names.</div>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Model registry</div>

# Model vs. model version

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div>

<div class="col">
<h4>Model</h4>
<div>A name for a job: <code>eurosat-triage</code>.</div>
</div>
<div class="col mt-5">
<h4>Model version</h4>
<div>One trained artifact registered under that name: <code>eurosat-triage</code> v3. It points at <b>exactly one run</b>.</div>
</div>
<div class="col mt-5">
<h4>Registry</h4>
<div>The list of model versions, plus labels such as "this one is in production" (Module 4).</div>
</div>

</div>
<div>

<div class="chain">
<span class="tag solid">prediction</span>
<span class="arr">↓ served by</span>
<span class="tag">model version</span>
<span class="arr">↓ produced by</span>
<span class="tag">run</span>
<span class="arr">↓ which used</span>
<div class="leaves"><span class="tag">code version</span><span class="tag">data version</span><span class="tag">config</span><span class="tag">environment</span></div>
</div>

<div class="small mt-4 text-center">The lineage chain. Every arrow is a recorded link, not a memory.</div>

</div>
</div>

<style>
.chain { display: flex; flex-direction: column; align-items: center; gap: 0.25rem; }
.chain .tag { margin: 0; }
.chain .arr { color: var(--muted); font-size: 0.75rem; }
.chain .leaves { display: flex; gap: 0.35rem; flex-wrap: wrap; justify-content: center; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · What to log</div>

# Automatically, or by hand

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-5">
<div>

#### Automatically, on every run

| Term | Recorded as |
|---|---|
| code | `git.commit`, `git.dirty` |
| data | `data.batches`, `data.bronze_manifest_md5`, `data.pipeline_commit`, `data.gold_sha256` |
| config | every value as a param, plus the effective config file |
| environment | `env.uv_lock_sha256`, `env.python`, `env.torch` |
| randomness | `seed` and `threads` (they're in the config) |

</div>
<div>

#### By hand, deliberately

- the **question** the run answers (the run's description)
- **why** a run was discarded
- the decision to **register** a version, and by whom

<div class="callout mt-5 text-sm">If a human has to remember to log it, assume it will be missing. Automate everything that can be automated, and keep the by-hand part short.</div>

</div>
</div>

<!--
These are the exact tags the hands-on adds (triage/lineage.py). Note git.dirty: "the commit plus some uncommitted changes" is NOT a code version. The detective task shows why.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Tools as implementations</div>

# One capability, several trackers

<div class="mt-3 text-sm">

| Tool | Licence | Runs inside an air gap? | Notes |
|---|---|---|---|
| **MLflow** | open source (Apache 2.0) | **yes**: one server, a database and a folder | what we use today, at `http://localhost:5000` |
| **ClearML** | SDK Apache 2.0, server source-available (SSPL) | yes, self-hosted | adds pipelines and job queues |
| **Weights & Biases** | commercial | SaaS, or a licensed self-managed server | polished UI, widely used in research |
| **Neptune.ai** | – | – | hosted service shut down in March 2026 after an acquisition; customer data deleted |

</div>

<div class="callout mt-3 text-sm">Ask the questions an enclave asks: <b>where is the metadata stored</b>, can it run <b>with no outbound network</b>, and what happens to your lineage <b>if the vendor disappears</b>?</div>

<div class="footline">[2] Neptune.ai, <i>Transition hub</i>: hosted service sunset on 5 March 2026, docs.neptune.ai/transition_hub.</div>

<!--
Neptune is the cautionary tale: lineage stored in someone else's SaaS can vanish with three months' notice. Source: docs.neptune.ai/transition_hub (sunset 5 March 2026).
Not a recommendation for MLflow over the others: it's the one that runs on a VPS with no account.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Lineage with streaming data</div>

# A batch lands: a new data version

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5">
<div>

| | Before | After batch 3 |
|---|---|---|
| `data.batches` | `1,2` | `1,2,3` |
| gold (test / val / train) | 492 / 492 / 3,944 | 739 / 739 / 5,914 |
| `data.gold_sha256` | `188fff1a…` | `f76a6207…` |
| `git.commit` | same | same |
| test accuracy | 68.5% | 68.6% |

</div>
<div>

Same code, same config, more data: the lineage shows exactly what changed.

<div class="callout mt-4 text-sm">But the <b>test set changed too</b>. Are 68.5% and 68.6% comparable? Not really. Module 4 adds a fixed <b>holdout set</b> so that model versions trained on different data versions can be compared.</div>

</div>
</div>

<!--
Numbers measured on our reference run (laptop, 4 threads). Participants see the same gold hashes; accuracies should agree within the tolerance.
-->

---
layout: center
class: text-center
---

<div class="kicker">15:15–15:50 · Hands-on 2</div>

# Where did this model come from?

<div class="lede mt-3">In pairs, each on your own VPS · <code>2-reproducibility/hands-on-2-lineage.md</code></div>

---
class: px-12 py-9
---

<div class="kicker">Hands-on 2 · Tracking and lineage</div>

# Make every run record its lineage

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-4">
<div>

```bash
cd ~/mlops-workshop/2-reproducibility/2-lineage   # if you aren't there already
make data && make mlflow       # mlflow in a second terminal
```

Open Firefox at **http://localhost:5000**

<div class="small mt-3">Five <code>TODO</code>s in <code>train.py</code>: start a run, log params and the config, set the lineage tags, log metrics, log the model.</div>

</div>
<div>

| Time | Step |
|---|---|
| 15:15 | Setup, then log one run |
| 15:25 | Compare 2–3 runs in the UI |
| 15:30 | `make land BATCH=3` → new data version → train |
| 15:35 | Register the batches 1–3 run: version 1 |
| 15:38 | **Detective** |

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Hands-on 2 · Detective</div>

# What did your partner change?

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5">
<div>

**Secretly**, make one change, train, and register a new version of `eurosat-triage`:

<ol class="steps mt-2">
<li><b>Config:</b> one value via <code>make train ARGS="…"</code></li>
<li><b>Code:</b> edit one line of <code>train.py</code>, <b>don't commit</b></li>
<li><b>Data pipeline:</b> change <code>SPLIT_SEED</code>, then <code>make data</code></li>
</ol>

</div>
<div>

Swap seats. Using **only** http://localhost:5000, compare the run behind the newest model version with the one before it. Name the change.

<div class="callout mt-5 text-sm">Which change could you see <b>happened</b>, but not <b>what</b> it was? What would you add to the lineage to close that gap?</div>

<div class="small mt-4">Afterwards, roll back: <code>git checkout -- . && make data</code>, then register the batches 1–3 run again, so the newest version is clean</div>

</div>
</div>

<!--
Expected: config is easy (params); the pipeline change shows in pipeline_commit "-dirty" and a new gold hash; the uncommitted code edit only shows git.dirty = true, with no diff. Fixes the room usually suggests: refuse dirty runs, or log the diff as an artifact. Both are valid; that's the discussion.
Batches 4+ are reserved for Module 3 and 4, so "an extra batch" is not one of the options.
The roll-back matters: Module 3's service and Module 4's quality gate both use the newest registered version, and their reference numbers assume it is the default-config run on batches 1–3 (test_acc 68.6%). Check that every VPS did it before 16:00.
-->

---
layout: center
class: text-center
---

<div class="kicker">15:50–16:00</div>

# Wrap-up

---
class: px-12 py-9
---

<div class="kicker">Wrap-up · The Development half, lit</div>

# What we pinned down today

<div class="grid grid-cols-[1fr_1.1fr] gap-6 mt-4 items-center">
<div class="text-sm">

| Term | Pinned by |
|---|---|
| code | Git commit + dirty flag, in lineage |
| data | bronze batches + versioned pipeline |
| config | YAML, logged with every run |
| environment | `uv.lock`, offline sync (container: take-home) |
| randomness | seeds + threads, a stated tolerance |
| context | tracking: runs, model versions, lineage |

</div>
<div class="flex justify-center"><LifecycleRing :size="460" half="dev" :notes="{ Data: 'bronze → gold', Experiment: 'tracked runs', Train: 'seeded, locked', Evaluate: '±0.5 pp' }" /></div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Wrap-up · Your post-its</div>

# What did the board say about reproducibility?

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>The board</h4>
<p>Here is how I clustered your post-its from 13:00. Which clusters are biggest? Would you move any post-it?</p>
</div>
<div class="col">
<h4>The equation</h4>
<p>Which of the six terms did the board already name? Which term did nobody write down?</p>
</div>
</div>

<!--
About 2 minutes. Walk through the cluster names, then hold them against the equation table on the previous slide. Likely gaps to look for: environment, randomness and context (who ran it, with what).
-->

---
class: px-12 py-9
---

<div class="kicker">Wrap-up · Back to this morning</div>

# Would you still define it the same way?

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div>

This morning, prompt D asked:

<div class="callout mt-2">What does "reproducible" mean? What would somebody need in order to rebuild a model that was trained a year ago?</div>

<div class="mt-5">Compare your table's answer with the equation. What did it leave out?</div>

</div>
<div>

#### At your table, 3 minutes

<div class="mt-2 text-lg"><b>Which term of the equation is hardest to pin down when you're air-gapped?</b></div>

<div class="small mt-4">One answer per table, with the reason. New terms go on the vocabulary sheet.</div>

</div>
</div>

<!--
Typical answers: environment (no PyPI: you need an internal mirror and a process for getting packages in), data (you can't re-download it, so bronze must really be immutable). The co-teacher records new terms.
-->

---
class: px-12 py-9
---

<div class="kicker">Module 2 · Take-home (optional)</div>

# Reproduce a model from its lineage alone

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5">
<div>

<ol class="steps">
<li><b>Containerise training:</b> a Dockerfile with <code>uv sync --frozen</code>; train inside it and compare with a host run</li>
<li><b>Pick model version 1.</b> Its author has left. Use only what MLflow recorded</li>
<li>Check out the commit, rebuild the data version with <code>make data BATCHES=…</code>, check the gold hash</li>
<li>Train in the container with the logged config, and compare the metrics</li>
</ol>

</div>
<div>

<div class="callout">Write down every place you had to <b>guess</b>. Each guess is a gap in the lineage.</div>

<div class="small mt-5"><code>2-reproducibility/take-home.md</code><br>Optional reading: Hydra and DVC compared with what we built.</div>

</div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Tomorrow · Day 2 · More</div>

# The model leaves the laptop

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-5 items-center">
<div>

Day 2 starts in the folder <code>3-monitoring/start</code>: everything from today, solved, plus the service. <code>2-reproducibility/solution</code> has today's solution.

<ol class="steps mt-4">
<li><b>Module 3, Monitoring:</b> the registered model becomes a service, and new batches arrive that aren't like the old ones</li>
<li><b>Module 4, Scalability:</b> many runs, more data, and automating the loop</li>
</ol>

<div class="footline">Build something better before building more. Today was Better.</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="300" half="ops" center="tomorrow" /></div>
</div>

---
class: px-12 py-9
---

<div class="kicker">Module 2 · Sources</div>

# Sources

<ul class="text-xs sources mt-4">
<li>[1] Skafte Detlefsen, N. et al. <i>Machine Learning Operations</i> (DTU course 02476), day 3: the industry perspective. https://skaftenicki.github.io/dtu_mlops/</li>
<li>[2] Neptune.ai. <i>Transition hub</i> (hosted service sunset, 5 March 2026). docs.neptune.ai/transition_hub</li>
</ul>

<style>
.sources { list-style: none; padding-left: 0; }
.sources li { margin-bottom: 0.45rem; }
</style>
