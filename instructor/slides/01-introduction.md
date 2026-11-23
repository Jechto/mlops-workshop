---
theme: default
title: "Module 1: Introduction to MLOps"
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

# Module 1: Introduction to MLOps

<p class="lede">What do we mean by MLOps, and what problems is it trying to solve?</p>

<div class="footline">Build something better before building more.</div>

<!--
Welcome. Introduce Nicki and Jesper. The repo, the handout PDFs and the vocabulary sheet are all in the repo participants were given.
No VPS in this module: laptops stay closed until the game at 11:10.
-->

---
class: px-12 py-9
---

<div class="kicker">Module 1 · This morning</div>

# Understand before we reproduce, observe and scale

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-7">
<div>

| | |
|---|---|
| 09:00 | **Lecture:** what MLOps is, and why ML is harder to run than to build |
| 09:40 | **Group discussion:** what MLOps means in our organisation |
| 10:20 | *Break* |
| 10:35 | **Lecture:** the ML lifecycle and a shared vocabulary |
| 11:10 | **Group exercise:** the failure-mode game |
| 11:50 | **Wrap-up** |

</div>
<div>

#### The goal of this module

<div class="mt-2">A <b>shared vocabulary</b> for MLOps that we can use for the next one and a half days.</div>

<div class="callout mt-5">Real-world ML is a <b>loop, not a line</b>.</div>

<div class="small mt-5">Today: <b>Better</b>. Understand → Reproduce.<br>Tomorrow: <b>More</b>. Observe → Scale → Automate.</div>

</div>
</div>

<!--
Point at the motto: build something better before building more. Module 1 is the "understand" step: no hands-on with code, lots of talking.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · What MLOps is</div>

# Let's agree that machine learning is fantastic

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>It works at a scale people can't</h4>
<p>A satellite delivers more image tiles in a day than an analyst team can look at in a month. A model can sort every one of them in minutes.</p>
</div>
<div class="col">
<h4>It is already part of how organisations decide</h4>
<p>What gets looked at first, what gets flagged, what gets ignored. The model's output becomes somebody's input.</p>
</div>
</div>

<div v-click class="callout mt-10">But errors happen. And a system that works at scale also fails at scale.</div>

<!--
Short and fast. The second column is the hook for later: once someone depends on the output, it is a system, not an experiment (that is prompt A in the discussion).
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · A story first</div>

# 1 August 2012: Knight Capital

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-6">
<div>

One of the largest US equity traders deploys new trading software before the market opens.

<div class="mt-3">In the first <b>45 minutes</b> after the market opens, trying to fill 212 customer orders, its system sends <b>more than 4 million orders</b> into the market.</div>

<div class="mt-3">The firm loses <b>more than $460 million</b>.</div>

</div>
<div v-click>

<div class="callout">
<b>Hands up, before we discuss:</b><br>
Was this a <b>machine learning</b> failure or a <b>software</b> failure?
</div>

<div class="small mt-4">Decide for yourself first. Then turn to your neighbour for 30 seconds.</div>

</div>
</div>

<div class="footline">Source: U.S. SEC, order 34-70694 (2013).</div>

<!--
Commit before discussing: everyone votes first (show of hands), THEN 30 s with a neighbour, then reveal. Most people will guess "ML / algorithm". Don't correct yet.
Timing: the first ~5 minutes of the lecture.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · A story first</div>

# It was a software failure

<ol class="steps mt-6">
<li>In 2003 a trading feature called <b>"Power Peg"</b> was retired, but its code was left on the servers: <b>dead code</b>.</li>
<li>The new release <b>repurposed the old flag</b> that used to switch Power Peg on.</li>
<li>The release was <b>copied to the servers by hand</b>. A technician missed one of eight servers, and nobody reviewed the deploy. On that server, the flag woke Power Peg up.</li>
<li>Before the market opened, 97 automated e-mails said <i>"Power Peg disabled"</i>. They were not designed as alerts, and nobody acted on them.</li>
</ol>

<div v-click class="callout mt-5">
Sculley et al. use exactly this case as their warning about <b>dead experimental code paths</b> in ML systems. Nothing here needed a neural network to go wrong. <b>ML systems are software</b>, and they fail like software first.
</div>

<div class="footline">SEC order 34-70694 (2013); Sculley et al., <i>Hidden Technical Debt in Machine Learning Systems</i>, NeurIPS 2015.</div>

<!--
The point: dead experimental code + manual deploy + no review + an ignored signal. Every one has an ML twin: old experiment branches, model files copied by hand, no gate before deploy, monitoring nobody reads. (Sculley quotes $465M; the SEC order says more than $460M, which is what we show.) We will meet the manual deploy again in the game.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The duality</div>

# Developing ML is easy. Running it is hard.

<div class="grid grid-cols-2 gap-10 mt-7">
<div class="col">
<h4>How we learn ML</h4>
<p class="mb-3">Courses and projects are a line. The feedback is a grade or a paper.</p>
<div class="flex items-center gap-2 text-sm mt-2">
<span class="tag">Data</span>→<span class="tag">Model</span>→<span class="tag">Accuracy</span>→<span class="tag solid">Done</span>
</div>
</div>
<div class="col">
<h4>What ML does in the real world</h4>
<p class="mb-2">The model meets new data, people depend on it, the world changes, and it has to be fixed and retrained. It never stops.</p>
<div class="flex justify-center"><LifecycleRing :size="220" :halves="false" /></div>
</div>
</div>

<!--
"Why do we focus on modelling? Because that is what we teach." Everyone in the room was trained on the left side. The rest of the workshop is about the right side.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · ML is software</div>

# Most ML failures in production are not ML failures

<div class="grid grid-cols-[1fr_1.3fr] gap-10 mt-8 items-center">
<div class="text-center">
<div style="font-size: 4.2rem; font-weight: 700; color: var(--dtu); line-height: 1">60 / 96</div>
<div class="small mt-3">production ML pipeline failures at Google<br>whose cause was <b>not</b> specific to ML</div>
</div>
<div>

Dependencies, configuration, deployment, permissions, resources, data plumbing: the problems of every software system.

<div class="mt-4">That is good news. We have decades of practice for these problems: version control, testing, automation, monitoring.</div>

<div class="callout mt-5">So first: treat ML as software. Then ask what is <i>different</i> about it.</div>

</div>
</div>

<div class="footline">Papasian &amp; Underwood, <i>How ML Breaks</i> (2020), as reported in Huyen, <i>Designing Machine Learning Systems</i> (2022), ch. 8.</div>

<!--
This figure is from a primary-ish source (Google engineers reviewing their own incidents). Deliberately NOT using the "85% of models never reach production" style statistics: they come from surveys and talks and an analytical audience will challenge them.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Hidden technical debt</div>

# The model is the smallest part of an ML system

<div class="sculley mt-6">
<div class="b" style="grid-area: cfg">Configuration</div>
<div class="b" style="grid-area: col">Data collection</div>
<div class="b" style="grid-area: feat">Feature extraction</div>
<div class="b" style="grid-area: ver">Data verification</div>
<div class="b ml" style="grid-area: ml">ML code</div>
<div class="b" style="grid-area: res">Machine resource management</div>
<div class="b" style="grid-area: ana">Analysis tools</div>
<div class="b" style="grid-area: proc">Process management tools</div>
<div class="b" style="grid-area: srv">Serving infrastructure</div>
<div class="b" style="grid-area: mon">Monitoring</div>
</div>

<div class="mt-5">The small dark box is what we train. Everything around it is what we have to build, run and maintain so that the box is useful.</div>

<div class="footline">Redrawn after Sculley et al., <i>Hidden Technical Debt in Machine Learning Systems</i>, NeurIPS 2015, Fig. 1.</div>

<style>
.sculley {
  display: grid;
  grid-template-columns: 1.6fr 1.1fr 1.2fr 0.5fr 1.4fr 1.3fr;
  grid-template-rows: 64px 64px 64px;
  grid-template-areas:
    "cfg col col ver srv srv"
    "cfg feat res ml  mon mon"
    "cfg ana res proc mon mon";
  gap: 6px;
}
.sculley .b {
  border: 1.5px solid #cfc8c0;
  background: #fff;
  display: grid;
  place-items: center;
  text-align: center;
  font-size: 0.78rem;
  padding: 4px;
  border-radius: 3px;
}
.sculley .ml { background: var(--ink); color: #fff; font-weight: 700; border-color: var(--ink); }
</style>

<!--
Sculley's point: ML code is a tiny fraction; the surrounding infrastructure is vast and complex. Technical debt in ML lives mostly OUTSIDE the model.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Hidden technical debt</div>

# Four kinds of debt that are special to ML

<div class="grid grid-cols-2 gap-x-10 gap-y-6 mt-7">
<div class="col">
<h4>Entanglement (CACE)</h4>
<p><b>C</b>hanging <b>A</b>nything <b>C</b>hanges <b>E</b>verything. Change the image normalisation, and every class threshold downstream moves.</p>
</div>
<div class="col">
<h4>Hidden feedback loops</h4>
<p>The model's output influences its own future training data. Analysts only label the tiles the model flagged.</p>
</div>
<div class="col">
<h4>Undeclared consumers</h4>
<p>Another team quietly reads your predictions into their own tool. You retrain, and their system breaks.</p>
</div>
<div class="col">
<h4>Changes in the external world</h4>
<p>A new sensor, a new season, a new region. The data moves; the model doesn't.</p>
</div>
</div>

<div class="callout mt-7">Keep these four in mind: you will meet them again in the failure-mode game.</div>

<div class="footline">Sculley et al. 2015. Examples rewritten for satellite-image triage.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The last mile</div>

# Why models get stuck between the laptop and production

<div class="grid grid-cols-3 gap-7 mt-8">
<div class="col">
<span class="tag">Reproduce</span>
<h4>"Works on my machine"</h4>
<p>Built in a notebook, on one laptop, with one set of package versions. Hard to rebuild, test or hand over.</p>
</div>
<div class="col">
<span class="tag">Hand over</span>
<h4>Manual handoffs</h4>
<p>The model is "thrown over the wall" from the people who built it to the people who run it. Slow, error-prone, nobody owns the gap.</p>
</div>
<div class="col">
<span class="tag">Operate</span>
<h4>Models decay</h4>
<p>The world changes, the data changes. Without monitoring and retraining, today's good model quietly becomes tomorrow's failure.</p>
</div>
</div>

<div class="footline">Each column is one of the next modules: Reproducibility, Monitoring, Scalability and automation.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Borrowing from software</div>

# If ML is software, maybe the answer comes from software

<div class="grid grid-cols-[1fr_1.15fr] gap-10 mt-7">
<div>

Software has long had two teams:

<ul class="mt-2">
<li><b>Dev</b> builds and improves the software.</li>
<li><b>Ops</b> runs the infrastructure it lives on.</li>
</ul>

<div class="mt-3">When they don't talk, Dev builds what Ops can't run, and Ops builds what Dev doesn't need.</div>

<div class="flex items-center gap-3 mt-6 text-sm">
<span class="tag solid">Dev</span><span style="border-left: 4px dashed var(--ink); height: 2.2rem"></span><span class="tag solid">Ops</span>
<span class="muted">the "wall of confusion"</span>
</div>

</div>
<div>

#### DevOps

<div class="callout mt-2">A set of practices that combines software development and IT operations, to shorten the development life cycle and deliver high-quality software continuously.</div>

<div class="mt-4">It is three things at once:</div>
<ul>
<li><b>Mindset:</b> everyone owns the whole lifecycle</li>
<li><b>Process:</b> everyone agrees how work moves through it</li>
<li><b>Technology:</b> tools that automate the moves</li>
</ul>

</div>
</div>

<!--
DevOps is the origin story, not vocabulary we'll test. Keep it short (2–3 min). The term "MLOps" is directly derived from it.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Why DevOps is not enough</div>

# Because of the data

<p class="lede">Five ways an ML system differs from ordinary software</p>

<div class="grid grid-cols-5 gap-4 mt-7">
<div class="col"><h4>Team</h4><p class="text-sm">Data scientists and researchers, often not software engineers.</p></div>
<div class="col"><h4>Development</h4><p class="text-sm">Experimental: many tries, most fail, and the winner must be rebuilt later.</p></div>
<div class="col"><h4>Testing</h4><p class="text-sm">Code tests are not enough: data must be validated and models evaluated.</p></div>
<div class="col"><h4>Deployment</h4><p class="text-sm">Often not one model but a pipeline that retrains and redeploys it.</p></div>
<div class="col"><h4>Production</h4><p class="text-sm">Models decay as the data changes, even if nobody touches the code.</p></div>
</div>

<div class="footline">Google Cloud, <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Why DevOps is not enough</div>

# CI, CD … and CT

<div class="grid grid-cols-3 gap-7 mt-8">
<div class="col">
<span class="tag">From DevOps, extended</span>
<h4>Continuous integration</h4>
<p>Test and validate not only code, but also <b>data, data schemas and models</b>.</p>
</div>
<div class="col">
<span class="tag">From DevOps, extended</span>
<h4>Continuous delivery</h4>
<p>Deliver not one service, but a <b>training pipeline</b> that deploys a prediction service.</p>
</div>
<div class="col">
<span class="tag solid">New in ML</span>
<h4>Continuous training</h4>
<p><b>Retrain and redeploy</b> the model automatically when new data arrives or performance drops.</p>
</div>
</div>

<div class="callout mt-8">Continuous training is the one genuinely new practice. It only works if the rest of the loop (reproducible training, monitoring, quality gates) is in place. That is Day 2's "Automate".</div>

<div class="footline">Google Cloud, <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · What practitioners say</div>

# Three Vs

<p class="lede">An interview study of ML engineers asked what makes ML in production succeed</p>

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="col"><h4>Velocity</h4><p>Iterate quickly: many experiments, fast feedback.</p></div>
<div class="col"><h4>Validation</h4><p>Catch errors early, before they reach users: data checks, evaluation, staged rollouts.</p></div>
<div class="col"><h4>Versioning</h4><p>Keep track of models, data and code, so you can compare and roll back.</p></div>
</div>

<div class="mt-8">Anti-patterns they report: <b>undocumented tribal knowledge</b> ("only Anna knows how to retrain it"), and a <b>mismatch between how ML is taught and how it is run</b>.</div>

<div class="footline">Shankar, Garcia, Hellerstein &amp; Parameswaran, <i>Operationalizing Machine Learning: An Interview Study</i>, 2022.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Tools are not the point</div>

# MLOps is not a tool stack

<div class="grid grid-cols-2 gap-10 mt-7">
<div class="col">
<h4>Why it often looks like one</h4>
<ul>
<li>It grew up next to cloud AI services and containers</li>
<li>Vendors sell stacks, not practices</li>
<li>Many of us come from research, closer to code than to system design</li>
</ul>
</div>
<div class="col">
<h4>What it actually is</h4>
<ul>
<li>Results are <b>reproducible and traceable</b></li>
<li>Changes are <b>validated automatically</b>, including data and models</li>
<li>Running models are <b>monitored</b> and <b>retrained</b> as the data changes</li>
</ul>
</div>
</div>

<div class="callout mt-8">In this workshop, every tool is <b>one implementation of a capability</b>. The capability is what you take home; the tool is replaceable, and everything we use is open source and runs offline.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · A working definition</div>

# A working definition, to be challenged

<div class="callout mt-8" style="font-size: 1.25rem; line-height: 1.5; padding: 1.1rem 1.4rem">
MLOps is the engineering practice of getting machine learning models into production and keeping them reliable there, by combining machine learning, software engineering and data engineering through <b>automation</b>, <b>versioning</b> and <b>monitoring</b>.
</div>

<div class="mt-6">This definition is deliberately incomplete. <b>In a moment you will write your own.</b></div>

<div class="small mt-3">Adapted and shortened from Kreuzberger, Kühl &amp; Hirschl, <i>Machine Learning Operations (MLOps): Overview, Definition, and Architecture</i>, IEEE Access 2023.</div>

<!--
Deliberately left out: PEOPLE (collaboration, roles, ownership) and the LOOP (feedback, continuous training, reproducibility is only implied). Do not say what is missing. The full definition is revealed after the discussion.
Leave this slide up while moving to the discussion.
-->

---
layout: center
class: text-center
---

<div class="kicker">09:40–10:20</div>

# Group discussion

<p class="lede">What does MLOps mean in our organisation?</p>

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Plan</div>

# Four steps, 40 minutes

<ol class="steps mt-6">
<li><b>5 min · alone, in silence.</b> Write your own one-sentence definition of MLOps on a post-it.</li>
<li><b>10 min · everyone, at the board.</b> Stick it on the board. Cluster the post-its by similarity, the first 3 minutes in silence. Then give each cluster a name.</li>
<li><b>20 min · at your table.</b> Two prompts per table. Write your own answer first, then discuss. Then rewrite the working definition on the A3 sheet.</li>
<li><b>5 min · plenary.</b> What did the clusters show? Each table reads out its rewritten definition.</li>
</ol>

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 1 · 5 min</div>

# Your definition, on a post-it

<div class="grid grid-cols-[1.3fr_1fr] gap-10 mt-8 items-center">
<div>

<p style="font-size: 1.3rem">"MLOps is …"</p>

<ul class="mt-6">
<li>One sentence, your own words</li>
<li>Alone and in silence. Don't compare yet</li>
<li>It's fine to disagree with the working definition</li>
</ul>

</div>
<div class="postit">MLOps is …</div>
</div>

<style>
.postit {
  background: #fde68a; width: 220px; height: 200px; transform: rotate(-3deg);
  box-shadow: 0 6px 14px rgba(0,0,0,0.12); padding: 1.2rem; font-size: 1.1rem; font-style: italic; color: #555;
}
</style>

<!--
Writing alone first beats brainstorming as a group (no production blocking). Hand out post-its and markers before showing this slide. Set a 5-minute timer.
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 2 · 10 min</div>

# Cluster the definitions

<ol class="steps mt-6">
<li>Everyone sticks their post-it on the board.</li>
<li><b>3 minutes in silence:</b> anyone can move any post-it next to ones that say something similar.</li>
<li>Then talk: give each cluster a <b>short name</b> and write it above the cluster.</li>
</ol>

<div class="callout mt-7">The cluster names are our first vocabulary. We will put them on the lifecycle ring after the break.</div>

<!--
Co-teacher: photograph the board when clustering is done, then type the cluster names and post-its into instructor/notes/1-room-record.md during the break (template there). Module 4's wrap-up comes back to them.
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 3 · 20 min</div>

# Five prompts

<div class="prompts mt-5">
<div><b>A</b><p><b>When does an experiment become a system?</b> What changes the moment somebody else depends on a model's output?</p></div>
<div><b>B</b><p><b>Who owns what?</b> Once a model is running, who is responsible for the data, the model, the service, and the decisions made from its output?</p></div>
<div><b>C</b><p><b>What does "production" mean?</b> Where is the point at which a model's mistakes start to cost something?</p></div>
<div><b>D</b><p><b>What does "reproducible" mean?</b> What would somebody need in order to rebuild a model that was trained a year ago?</p></div>
<div><b>E</b><p><b>A prediction from six months ago is questioned.</b> What would you need to answer "why did the model say that?"</p></div>
</div>

<style>
.prompts { display: grid; gap: 0.55rem; }
.prompts > div { display: grid; grid-template-columns: 2rem 1fr; align-items: start; border-top: 1px solid var(--line); padding-top: 0.45rem; }
.prompts > div > b { color: var(--dtu); font-size: 1.2rem; line-height: 1.2; }
.prompts p { font-size: 0.92rem; }
</style>

<!--
The prompts are phrased so they can be answered in the abstract; nobody needs to describe their own system. The printed prompt cards are in 1-introduction/discussion-prompts.md.
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 3 · 20 min</div>

# At your table

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-6">
<div>

| Table | Prompts |
|---|---|
| 1 | A · B |
| 2 | C · D |
| 3 | E · A |
| 4 | B · C |
| 5 | D · E |
| 6 | B · D |

</div>
<div>

<ol class="steps">
<li><b>2 min, alone:</b> jot your own answer to each prompt.</li>
<li><b>12 min:</b> discuss both prompts at the table.</li>
<li><b>6 min:</b> rewrite the working definition on the A3 sheet. What would you add, remove or change?</li>
</ol>

<div class="callout mt-4 text-sm">MLOps is the engineering practice of getting ML models into production and keeping them reliable there, by combining ML, software engineering and data engineering through automation, versioning and monitoring.</div>

</div>
</div>

<!--
Commit, then discuss: everybody writes before the table talks. Walk between tables. At 14 min, call "6 minutes: rewrite the definition".
With fewer than 6 tables, drop rows from the bottom.
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 4 · 5 min</div>

# What did we find?

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>The board</h4>
<p>Which clusters are biggest? Is anything missing on the board that we would expect?</p>
</div>
<div class="col">
<h4>The A3 sheets</h4>
<p>Each table: read your rewritten definition. What did you add? What did you take out?</p>
</div>
</div>

<div class="callout mt-8">Keep the board up. We come back to it at 11:50, and again at the very end of the workshop tomorrow.</div>

---
class: px-12 py-9
---

<div class="kicker">Group discussion · What the literature says</div>

# The full definition

<div class="grid grid-cols-[1.25fr_1fr] gap-8 mt-5">
<div>

<p class="text-sm" style="line-height: 1.5">"MLOps is a paradigm, including aspects like best practices, sets of concepts, as well as a development culture when it comes to the end-to-end conceptualization, implementation, monitoring, deployment, and scalability of machine learning products. Most of all, it is an engineering practice that leverages three contributing disciplines: machine learning, software engineering (especially DevOps), and data engineering. MLOps is aimed at productionizing machine learning systems by bridging the gap between development (Dev) and operations (Ops)."</p>

<div class="small mt-3">Kreuzberger, Kühl &amp; Hirschl, IEEE Access 2023.</div>

</div>
<div>

#### Nine principles

<ul class="text-sm">
<li>CI/CD automation</li>
<li>Workflow orchestration</li>
<li>Reproducibility</li>
<li>Versioning of data, model and code</li>
<li v-mark.highlight.yellow="1">Collaboration</li>
<li v-mark.highlight.yellow="1">Continuous ML training and evaluation</li>
<li>ML metadata tracking and logging</li>
<li>Continuous monitoring</li>
<li v-mark.highlight.yellow="1">Feedback loops</li>
</ul>

</div>
</div>

<!--
Click: highlight what our working definition left out: people (collaboration, roles) and the loop (continuous training, feedback). Ask: which table caught it? What did tables add that is NOT in this list? (Those are the room's contributions worth keeping.)
-->

---
layout: center
class: text-center
---

<div class="kicker">10:20–10:35</div>

# Break

<p class="lede">Back at 10:35: the ML lifecycle and a shared vocabulary.</p>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · The ML lifecycle</div>

# Where do your clusters land?

<div class="grid grid-cols-[1fr_1fr] gap-8 mt-3 items-center">
<div class="flex justify-center"><LifecycleRing :size="350" /></div>
<div>

<p>Before we go through the ring: here are the cluster names from the board.</p>

<div class="mt-4"><b>Which stage of the ring does each cluster belong to?</b> Some will span several stages. Some may not fit anywhere: those are worth talking about.</div>

<div class="callout mt-6 text-sm">Facilitator: write the cluster names on post-its and place them around the printed ring on the board.</div>

</div>
</div>

<!--
Discussion before telling: the room has already explored the problem, so this lecture refers back to it. 3–4 minutes. Typical: "automation" lands on Package/Deploy, "monitoring" on Monitor, "reproducibility" on the Development half; "collaboration"/"people" don't fit one stage, which is the point of the wall-of-confusion slide later.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · The ML lifecycle</div>

# Not our invention: independent sources draw a loop

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="col">
<span class="tag">Microsoft, 2019</span>
<h4>Nine stages, with feedback loops</h4>
<p class="text-sm">Model requirements → data collection → data cleaning → data labelling → feature engineering → model training → model evaluation → model deployment → model monitoring, with arrows back to earlier stages.</p>
</div>
<div class="col">
<span class="tag">Interview study, 2022</span>
<h4>Four tasks, repeated</h4>
<p class="text-sm">Data collection and labelling → experimentation → evaluation and deployment → monitoring and response, and back again.</p>
</div>
<div class="col">
<span class="tag">Google</span>
<h4>An automated pipeline</h4>
<p class="text-sm">Data extraction and validation → preparation → training → evaluation and validation → serving → monitoring, which triggers the pipeline again.</p>
</div>
</div>

<div class="callout mt-7">Different words, same shape. Practitioners converge on a <b>loop with feedback</b>, not a line.</div>

<div class="footline">Amershi et al., ICSE-SEIP 2019; Shankar et al. 2022; Google Cloud, <i>MLOps: Continuous delivery and automation pipelines</i>.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · The ML lifecycle</div>

# The lifecycle ring

<div class="grid grid-cols-[1.05fr_1fr] gap-6 mt-1 items-center">
<div class="flex justify-center"><LifecycleRing :size="390" /></div>
<div>

<ol class="steps text-sm">
<li><b>Data</b> arrives, is checked and versioned</li>
<li><b>Experiment</b>: try ideas, compare runs</li>
<li><b>Train</b> the chosen configuration</li>
<li><b>Evaluate</b>: is it good enough, and better than what runs today?</li>
<li><b>Package</b> the model with everything it needs to run</li>
<li><b>Deploy</b> it where people can use it</li>
<li><b>Monitor</b> what it sees and what it does</li>
<li><b>Feedback</b>: corrections and new labels flow back to Data</li>
</ol>

</div>
</div>

<!--
Eight stages, two halves. This ring comes back in every module: Module 2 lives in the Development half, Module 3 at Monitor → Feedback, Module 4 across both halves.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Artifacts and metadata</div>

# Every stage produces something, and must record something

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>Artifact</h4>
<p>What a stage <b>produces</b> and hands to the next stage: a data version, a trained model, an evaluation report, a container image.</p>
</div>
<div class="col">
<h4>Metadata</h4>
<p>What must be <b>recorded</b> about how the artifact was made: which inputs, which code, which settings, when, by whom, with what result.</p>
</div>
</div>

<div class="callout mt-8">An artifact without metadata is a file nobody can trust. Most of what goes wrong in ML is a missing piece of metadata.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Running example</div>

# Our running example: satellite-image triage

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-6">
<div>

<p>Image tiles arrive from a satellite. A model sorts each tile into a land-use class, so analysts can look at the right tiles first.</p>

<ul class="mt-4">
<li><b>EuroSAT:</b> 27,000 Sentinel-2 tiles, 64 × 64 pixels, RGB</li>
<li><b>10 classes:</b> Annual crop, Forest, Herbaceous vegetation, Highway, Industrial, Pasture, Permanent crop, Residential, River, Sea/lake</li>
<li><b>Model:</b> a small CNN that trains on a CPU in minutes</li>
</ul>

<div class="mt-4">We carry this one project through all four modules.</div>

</div>
<div>

<div class="callout"><b>Why this example?</b><br>New imagery keeps arriving, sensors and seasons change, and analysts correct the model. It needs the whole loop.</div>

<div class="small mt-5">Helber et al., <i>EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification</i>, 2019.</div>

</div>
</div>

---
clicks: 9
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Around the ring</div>

# The triage model, stage by stage

<div class="grid grid-cols-[0.95fr_1.25fr] gap-6 mt-2 items-center">
<div class="flex justify-center">
<LifecycleRing :size="330" :active="['Data','Experiment','Train','Evaluate','Package','Deploy','Monitor','Feedback'][$clicks - 1] ?? null" center="EuroSAT triage" />
</div>
<div>

<table class="ring-walk">
<thead><tr><th>Stage</th><th>Artifact</th><th>Metadata to record</th></tr></thead>
<tbody>
<tr v-click="1"><td>Data</td><td>A data version: the batches of tiles and labels</td><td>Source, arrival date, hashes, class counts, pipeline version</td></tr>
<tr v-click="2"><td>Experiment</td><td>Runs, grouped into experiments</td><td>Configuration, code version, data version, seed, metrics</td></tr>
<tr v-click="3"><td>Train</td><td>A model version (weights file)</td><td>The run it came from, environment, duration</td></tr>
<tr v-click="4"><td>Evaluate</td><td>An evaluation report</td><td>Per-class accuracy, which test data, comparison with the live model</td></tr>
<tr v-click="5"><td>Package</td><td>A container image with the model</td><td>Image digest, locked dependencies, model version inside</td></tr>
<tr v-click="6"><td>Deploy</td><td>A running prediction service</td><td>Which model version is live where, since when, the previous one</td></tr>
<tr v-click="7"><td>Monitor</td><td>Metrics, dashboards, alerts</td><td>Input statistics, prediction mix, latency, errors</td></tr>
<tr v-click="8"><td>Feedback</td><td>Corrected labels from analysts</td><td>Who corrected what, when, for which prediction</td></tr>
</tbody>
</table>

</div>
</div>

<style>
.ring-walk { font-size: 0.7rem; line-height: 1.3; }
.ring-walk th { font-size: 0.62rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--dtu); padding: 0.15rem 0.4rem; }
.ring-walk td { padding: 0.2rem 0.4rem; border-top: 1px solid var(--line); vertical-align: top; }
.ring-walk td:first-child { font-weight: 700; white-space: nowrap; }
</style>

<!--
Walk the ring with the EuroSAT story. One click per stage (about 1 minute each).
[click] Data: tiles arrive in batches; we never modify a batch once it has landed (Module 2 calls this the bronze layer).
[click] Experiment: run vs experiment. A run is one training execution; an experiment is a named group of runs answering one question.
[click] Train: model vs model version. "The model" is the idea; a model version is one specific trained file, traceable to one run.
[click] Evaluate: on the next slide we split this into two checks.
[click] Package: the model is useless without the code and environment to run it.
[click] Deploy: "which version is live?" must have an answer.
[click] Monitor: the model can be wrong without anything crashing.
[click] Feedback: analysts' corrections become new labels and flow back to Data. Careful: next slides.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Metadata, concretely</div>

# What to record for every run

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-6">
<div>

<ul>
<li>The <b>versions</b> of the code and of each pipeline step</li>
<li>The <b>parameters</b> and configuration</li>
<li>Start and end <b>times</b></li>
<li>Where the produced <b>artifacts</b> are stored</li>
<li>A pointer to the <b>previous model version</b>, for rollback</li>
<li>The <b>evaluation metrics</b>, on training and test data</li>
</ul>

<div class="footline">After Google Cloud, <i>MLOps: Continuous delivery and automation pipelines</i>.</div>

</div>
<div>

#### Lineage

<div class="mt-1">The recorded links from a model version back to everything that made it.</div>

<div class="lineage mt-4">
<span class="tag solid">prediction</span><span>→</span><span class="tag">model version</span><span>→</span><span class="tag">run</span><span>→</span>
<span class="tag">code version</span><span class="tag">data version</span><span class="tag">configuration</span><span class="tag">environment</span>
</div>

<div class="callout mt-5 text-sm">Lineage is what answers prompt E: "why did the model say that, six months ago?"</div>

</div>
</div>

<style>
.lineage { display: flex; flex-wrap: wrap; gap: 0.35rem; align-items: center; }
.lineage .tag { margin: 0; }
</style>

<!--
Lineage is Module 2's second hands-on. Ask table(s) that had prompt E what they came up with: it is usually this list.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Evaluate</div>

# Two checks, not one

<div class="grid grid-cols-[1fr_1fr_0.8fr] gap-8 mt-7 items-start">
<div class="col">
<span class="tag">Before training</span>
<h4>Data check</h4>
<ul class="text-sm">
<li>Does the data match the expected <b>schema</b>? (10 classes, 64 × 64, RGB)</li>
<li>Are the <b>values</b> what we expect? (brightness range, class balance)</li>
<li>Are training and test data really separate?</li>
</ul>
</div>
<div class="col">
<span class="tag">Before deploying</span>
<h4>Model check</h4>
<ul class="text-sm">
<li>Is the new model version <b>at least as good as the live one</b> on a fixed <b>holdout set</b> that never changes?</li>
<li>Is it good enough <b>for every class</b>, not just on average?</li>
<li>Roll out carefully: to a few users first</li>
</ul>
</div>
<div class="flex justify-center"><LifecycleRing :size="200" active="Evaluate" :halves="false" center="" /></div>
</div>

<div class="callout mt-7">A check that runs automatically every time, and can say no, is a <b>quality gate</b>. Module 4 builds one.</div>

<div class="footline">After Google Cloud, <i>MLOps: Continuous delivery and automation pipelines</i>; Shankar et al. 2022.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Package → Deploy</div>

# The handoff: who owns what?

<div class="grid grid-cols-[0.9fr_1.2fr] gap-8 mt-3 items-center">
<div class="flex justify-center"><LifecycleRing :size="300" wall :highlight="['Package', 'Deploy']" /></div>
<div>

<p>Most responsibility questions meet at one place on the ring: where a packaged model is handed over to be deployed and run. That is the old <b>wall of confusion</b>.</p>

<div class="mt-4 text-sm">Roles that MLOps involves:</div>
<div class="flex flex-wrap gap-1 mt-2">
<span class="tag">Business stakeholder</span><span class="tag">Solution architect</span><span class="tag">Data scientist</span><span class="tag">Data engineer</span><span class="tag">Software engineer</span><span class="tag">DevOps engineer</span><span class="tag">ML engineer / MLOps engineer</span>
</div>

<div class="callout mt-4 text-sm">Tables with prompt B: who did you put on each side of the wall? One person can hold several roles; every role needs an owner.</div>

</div>
</div>

<div class="footline">Roles from Kreuzberger, Kühl &amp; Hirschl 2023.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Monitor</div>

# Drift: when the world moves and the model doesn't

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="col">
<h4>Covariate shift</h4>
<p class="text-sm mb-2">The <b>inputs</b> change.</p>
<p class="text-sm muted">The provider recalibrates its sensor, or winter arrives: tiles look different, but the classes mean the same.</p>
</div>
<div class="col">
<h4>Label shift</h4>
<p class="text-sm mb-2">The <b>class mix</b> changes.</p>
<p class="text-sm muted">The satellite starts covering a coastal region: far more "Sea/lake" and "River" tiles than in training.</p>
</div>
<div class="col">
<h4>Concept shift</h4>
<p class="text-sm mb-2">The <b>meaning</b> changes.</p>
<p class="text-sm muted">Analysts decide that solar farms on fields now count as "Industrial". Same tiles, new right answer.</p>
</div>
</div>

<div class="callout mt-8">None of these crash anything. Accuracy drops quietly, and labels to prove it often arrive late. Module 3 is about seeing it anyway.</div>

<div class="footline">After Huyen, <i>Designing Machine Learning Systems</i> (2022), ch. 8.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Feedback</div>

# Careful: the model can shape its own training data

<div class="grid grid-cols-[1fr_0.75fr] gap-8 mt-5 items-center">
<div>

<ol class="steps">
<li>The model ranks tiles; analysts look at the top of the list.</li>
<li>Analysts correct what they look at. Those corrections become new labels.</li>
<li>Tiles the model ranked low are never looked at, so its mistakes there are never corrected.</li>
<li>The next model is trained on labels the previous model chose.</li>
</ol>

<div class="callout mt-5">A <b>hidden feedback loop</b>. The Feedback stage needs a rule for what gets labelled, not just a pipe back to Data.</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="250" :highlight="['Feedback', 'Data']" :halves="false" center="" /></div>
</div>

<div class="footline">Sculley et al. 2015.</div>

<!--
One common fix: label a random sample of tiles as well, regardless of what the model ranked.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Vocabulary</div>

# The words we will use for the next day and a half

<div class="grid grid-cols-3 gap-x-8 gap-y-3 mt-6 vocab">
<div><b>Lifecycle ring</b><p>The loop from Data to Feedback and back</p></div>
<div><b>Artifact</b><p>What a stage produces</p></div>
<div><b>Metadata</b><p>What is recorded about how it was made</p></div>
<div><b>Run</b><p>One execution of training</p></div>
<div><b>Experiment</b><p>A named group of runs answering one question</p></div>
<div><b>Model version</b><p>One trained model, traceable to one run</p></div>
<div><b>Data version</b><p>Exactly which data a model was trained on</p></div>
<div><b>Lineage</b><p>The links from a model version back to its inputs</p></div>
<div><b>Pipeline</b><p>Automated, versioned steps from data to model</p></div>
<div><b>Deployment</b><p>A model version made available to its users</p></div>
<div><b>Production</b><p>Where mistakes start to cost something</p></div>
<div><b>Monitoring · drift</b><p>Watching a running model · the world moving away from its training data</p></div>
</div>

<div class="callout mt-6">The full list is on the <b>vocabulary sheet</b> (<code>handouts/vocabulary.pdf</code>). Its back has the terms the next three modules add. The room's words go on it at the wrap-up.</div>

<style>
.vocab > div { border-top: 1px solid var(--line); padding-top: 0.35rem; }
.vocab b { font-size: 0.9rem; }
.vocab p { font-size: 0.78rem; color: var(--muted); }
</style>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · How mature are we?</div>

# One slide on maturity

<div class="grid grid-cols-2 gap-10 mt-6">
<div>

#### Levels of automation (Google)

<div class="mt-2">
<div class="mt-2"><span class="tag solid">Level 0</span> <b>Manual.</b> Notebooks, scripts, hand-copied models. Deploys are rare events.</div>
<div class="mt-3"><span class="tag solid">Level 1</span> <b>Automated training pipeline.</b> New data triggers retraining: continuous training.</div>
<div class="mt-3"><span class="tag solid">Level 2</span> <b>Automated CI/CD of the pipeline itself.</b> New ideas reach production safely and often.</div>
</div>

</div>
<div>

#### What a readiness review tests (ML Test Score)

<ul class="mt-2">
<li>Features and data</li>
<li>Model development</li>
<li>ML infrastructure</li>
<li>Monitoring</li>
</ul>

<div class="callout mt-5 text-sm">Most teams start at level 0, and that is fine. The goal is not a level; it is knowing which of your gaps hurts most.</div>

</div>
</div>

<div class="footline">Google Cloud, <i>MLOps: Continuous delivery and automation pipelines</i>; Breck et al., <i>The ML Test Score</i>, IEEE Big Data 2017.</div>

---
layout: center
class: text-center
---

<div class="kicker">11:10–11:50</div>

# The failure-mode game

<p class="lede">Where in the lifecycle do things go wrong, and what would have prevented it?</p>

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · How it works</div>

# One laptop per table, three cards

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-6">
<div>

<ol class="steps">
<li>Open <b>failure-mode.skaftenicki.dev</b> on one laptop per table and press <b>Join</b>.</li>
<li>Every table gets the <b>same three cards</b>: things that went wrong with the triage model.</li>
<li>For each card, pick the <b>stage</b> on the ring where it went wrong, and the one <b>capability</b> that would have prevented it.</li>
<li><b>Lock in.</b> Nobody sees anyone else's answers until every table has locked in.</li>
</ol>

</div>
<div>

<div class="callout"><b>15 minutes</b> for three cards. Argue at your table: you only get one answer per card.</div>

<div class="small mt-5">There is no single right answer. What we are after is <b>where tables disagree</b>.</div>

<div class="small mt-5">Remember the four kinds of debt: entanglement, hidden feedback loops, undeclared consumers, changes in the external world.</div>

</div>
</div>

<!--
Timing (40 min): 5 setup → 15 placing → 15 debrief (reveal, re-vote on the most contested card, our take) → 5 module reveal. Do NOT cut the debrief: that is where the learning is.
Facilitator: open https://failure-mode.skaftenicki.dev/projector#key=… on the projector laptop BEFORE the module starts and start a new game with "keep current tables" unticked. Cards 1, 4, 7 (one per module) are the default deal.
If the site is down: use the backup slides at the end of this deck (cards, ring, capability list on paper; tables hold up stage numbers).
-->

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Play</div>

# Over to the game

<div class="grid grid-cols-[1fr_1fr] gap-10 mt-8 items-center">
<div>

<p style="font-size: 1.6rem; font-weight: 700; color: var(--dtu)">failure-mode.skaftenicki.dev</p>

<ol class="steps mt-6">
<li>Join</li>
<li>Pick a stage on the ring for each card</li>
<li>Pick one capability</li>
<li>Lock in</li>
</ol>

</div>
<div class="flex justify-center"><LifecycleRing :size="300" :halves="false" /></div>
</div>

<!--
Switch the projector to the browser (/projector). Order of the debrief, driven by the projector:
1. Reveal: the card list sorted by disagreement. Start with the most contested card. Ask a table on each side to argue.
2. Re-vote on the most contested card. Did anyone move? Why?
3. Debrief each card with "our take" (one answer, not the only right one).
4. Module reveal: which module covers each card. Then come back to the next slide.
-->

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Where we go from here</div>

# The rest of the workshop, on the ring

<div class="grid grid-cols-3 gap-6 mt-5">
<div class="col items-center">
<span class="tag">Today 13:00 · Module 2</span>
<h4>Reproducibility</h4>
<LifecycleRing :size="220" half="dev" :halves="false" center="" />
<div class="text-sm mt-2">Can somebody else reproduce what we did, and tell where a result came from?</div>
</div>
<div class="col items-center">
<span class="tag">Tomorrow 09:00 · Module 3</span>
<h4>Monitoring</h4>
<LifecycleRing :size="220" :highlight="['Monitor', 'Feedback']" :halves="false" center="" />
<div class="text-sm mt-2">How do we know whether an ML system is still working?</div>
</div>
<div class="col items-center">
<span class="tag">Tomorrow 13:00 · Module 4</span>
<h4>Scalability</h4>
<LifecycleRing :size="220" :highlight="['Experiment', 'Train', 'Deploy', 'Feedback']" :halves="false" center="" />
<div class="text-sm mt-2">How do we move from one experiment, model or user to many?</div>
</div>
</div>

<!--
Connect each module to the cards just played: "Which model was that?" → Module 2; "New sensor, same model" → Module 3; "The backlog" → Module 4. The crossing cards (manual deploy, renamed folder) show the stages need each other: Module 4 ends with automating the whole loop.
-->

---
layout: center
class: text-center
---

<div class="kicker">11:50–12:00</div>

# Wrap-up

---
class: px-12 py-9
---

<div class="kicker">Wrap-up</div>

# Before you look at any slide again

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>1 · One word per table</h4>
<p>Without looking at notes: each table names <b>one term</b> from this morning, and what it means in one sentence.</p>
</div>
<div class="col">
<h4>2 · Back to the board</h4>
<p><b>Did the clusters move?</b> Is there a post-it you would now put somewhere else, or a cluster that is missing?</p>
</div>
</div>

<!--
Retrieval beats re-reading: ask for recall before showing the sheet. 2–3 min each.
Co-teacher: record new terms and any changes to the clusters in instructor/notes/1-room-record.md.
-->

---
class: px-12 py-9
---

<div class="kicker">Wrap-up</div>

# Take home

<div class="grid grid-cols-2 gap-10 mt-7">
<div class="col">
<span class="tag">Handout</span>
<h4>Vocabulary sheet</h4>
<p>This morning's terms on the front, the next modules' terms on the back: <code>handouts/vocabulary.pdf</code>. We add the room's words tonight and hand out the updated sheet tomorrow morning.</p>
</div>
<div class="col">
<span class="tag">Optional take-home</span>
<h4>Your workflow on the ring</h4>
<p>A private one-page worksheet: map your own team's ML workflow onto the ring, list each stage's artifacts and what you record today, and pick your top three failure modes. Keep it to yourself.</p>
<div class="small mt-2"><code>1-introduction/take-home.md</code></div>
</div>
</div>

<div class="callout mt-8"><b>Lunch until 13:00.</b> Over lunch or at 13:00: log in to your participant VPS once, so Module 2 can start on time.</div>

---
class: px-12 py-9
---

<div class="kicker">Module 1 · Sources</div>

# Sources

<ul class="text-xs sources mt-4">
<li>U.S. Securities and Exchange Commission. Press release 2013-222 and administrative order, Release No. 34-70694, <i>In the Matter of Knight Capital Americas LLC</i>, 2013.</li>
<li>Sculley, D. et al. <i>Hidden Technical Debt in Machine Learning Systems</i>. NeurIPS 2015.</li>
<li>Huyen, C. <i>Designing Machine Learning Systems</i>. O'Reilly, 2022, ch. 8 (citing Papasian &amp; Underwood, <i>How ML Breaks</i>, 2020).</li>
<li>Google Cloud. <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>. Cloud Architecture Center.</li>
<li>Kreuzberger, D., Kühl, N. &amp; Hirschl, S. <i>Machine Learning Operations (MLOps): Overview, Definition, and Architecture</i>. IEEE Access, 2023.</li>
<li>Shankar, S., Garcia, R., Hellerstein, J. M. &amp; Parameswaran, A. G. <i>Operationalizing Machine Learning: An Interview Study</i>. arXiv:2209.09125, 2022.</li>
<li>Amershi, S. et al. <i>Software Engineering for Machine Learning: A Case Study</i>. ICSE-SEIP 2019.</li>
<li>Breck, E. et al. <i>The ML Test Score: A Rubric for ML Production Readiness and Technical Debt Reduction</i>. IEEE Big Data 2017.</li>
<li>Helber, P. et al. <i>EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification</i>. IEEE JSTARS, 2019.</li>
</ul>

<style>
.sources li { margin-bottom: 0.45rem; }
</style>

---
layout: center
class: text-center
---

<div class="kicker">Backup</div>

# If the game site is down

<p class="lede">Play the same three cards on paper</p>

<!--
Backup plan: show the next three slides. Each table writes stage + capability (letter) for each card on a sheet and holds it up on "reveal". Count by hand on the whiteboard, re-vote on the card with the most spread, then debrief with "our take" from exercises/failure-mode-game/public/js/content.js.
-->

---
class: px-12 py-9
---

<div class="kicker">Backup · The cards</div>

# Three things that went wrong

<div class="grid grid-cols-3 gap-7 mt-7">
<div class="col">
<span class="tag">Card 1</span>
<h4>Which model was that?</h4>
<p class="text-sm">In March the model hit 91%. Today nobody can rebuild it: the training subset, the seed and the learning rate were never written down.</p>
</div>
<div class="col">
<span class="tag">Card 2</span>
<h4>New sensor, same model</h4>
<p class="text-sm">The imagery provider recalibrates its sensor, and tiles arrive slightly brighter. For six weeks the model labels far more tiles "Industrial", and nobody notices.</p>
</div>
<div class="col">
<span class="tag">Card 3</span>
<h4>The backlog</h4>
<p class="text-sm">A collection of 2 million new tiles arrives at once. Inference on the single CPU server will take nine days, but the analysts need results this week.</p>
</div>
</div>

<div class="callout mt-8">For each card: which <b>stage</b> did it go wrong in, and which <b>capability</b> would have prevented it?</div>

---
class: px-12 py-9
---

<div class="kicker">Backup · Stages and capabilities</div>

# Pick one stage and one capability per card

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-3 items-center">
<div class="flex justify-center"><LifecycleRing :size="330" :halves="false" /></div>
<div>

<ol class="caps text-sm">
<li><b>A</b> Data versioning</li>
<li><b>B</b> Data validation</li>
<li><b>C</b> Experiment tracking</li>
<li><b>D</b> Pinned environment (containers)</li>
<li><b>E</b> Model registry</li>
<li><b>F</b> Automated build &amp; deploy (CI/CD)</li>
<li><b>G</b> Input drift monitoring</li>
<li><b>H</b> Performance monitoring</li>
<li><b>I</b> Feedback &amp; relabelling process</li>
<li><b>J</b> Scalable compute</li>
</ol>

</div>
</div>

<style>
.caps { list-style: none !important; margin-left: 0 !important; padding: 0; }
.caps li { list-style: none; margin-left: 0 !important; border-top: 1px solid var(--line); padding: 0.28rem 0; }
.caps b { display: inline-block; width: 1.4rem; color: var(--dtu); }
</style>
