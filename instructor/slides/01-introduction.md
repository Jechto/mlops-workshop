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

<div class="flex justify-center mt-6"><img src="/img/title-mlops-cycle.png" alt="The ML, Dev and Ops loops" style="max-height: 250px; max-width: 80%" /></div>

<div class="footline">Build something better before building more.</div>

<!--
Welcome. Introduce Nicki and Jesper. The repo, the handout PDFs and the vocabulary sheet are all in the repo participants were given.
No VPS in this module: laptops stay closed until the game at 11:10.
-->

---
class: px-12 py-9
---

<div class="kicker">Module 1 · Your teacher</div>

# Who am I?

<div class="grid grid-cols-[1.15fr_1fr] gap-10 mt-6">
<div>

- Associate Professor at DTU Compute
- Senior Researcher at CAISA
- Research in MLOps, efficient machine learning, machine learning development, agentic engineering
- Open-source developer
- Part-time ML Engineer at [Lightning AI](https://lightning.ai/)
- Technical advisor for 5 DTU startups

<div class="callout mt-5">A good mix between the academic and the industrial world.</div>

</div>
<div class="flex flex-col gap-4">
<img src="/img/nicki.jpg" alt="Nicki Skafte Detlefsen" class="rounded" style="max-height: 210px; object-fit: cover" />
<div class="grid grid-cols-2 gap-3">
<img src="/img/research-figure.jpg" alt="A research figure" class="rounded border" style="height: 90px; width: 100%; object-fit: cover" />
<img src="/img/sculley-fig1.png" alt="The hidden technical debt figure" class="rounded border bg-white" style="height: 90px; width: 100%; object-fit: contain" />
</div>
</div>
</div>

<!--
Then hand over to Jesper for a short introduction of himself.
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

# Let's agree that ML/AI is fantastic

<div class="grid grid-cols-3 gap-6 mt-6 story">
<div><h4>Chatbots</h4><img src="/img/good-chatbot.jpg" alt="A chatbot interface" /></div>
<div><h4>Self-driving cars</h4><img src="/img/good-driving.jpg" alt="Panoptic segmentation of a street scene" /></div>
<div><h4>Efficient diagnoses</h4><img src="/img/good-diagnosis.jpg" alt="AI screening of a chest X-ray" /></div>
</div>

<div class="mt-6">It works at a scale people can't: a satellite delivers more image tiles in a day than an analyst team can look at in a month. And its output is already somebody's input: what gets looked at first, flagged, or ignored.</div>

<div class="footline">[1] chatgpt.com<br>[2] NVIDIA, <i>Drive Labs: panoptic segmentation</i>, blogs.nvidia.com<br>[3] Innovation Hub HK, <i>AIXChest: X-ray screening with AI</i>, innovationhub.hk</div>

<style>
.story img { height: 150px; width: 100%; object-fit: cover; border-radius: 3px; border: 1px solid var(--line); }
</style>

<!--
Short and fast. The point at the end is the hook for later: once someone depends on the output, it is a system, not an experiment (prompt A in the discussion: what does "production" mean?).
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · What MLOps is</div>

# But errors do happen

<div class="grid grid-cols-3 gap-6 mt-6 story">
<div><h4>Chatbots</h4><img src="/img/bad-chatbot.jpg" alt="Tweets from Microsoft's Tay chatbot" /></div>
<div><h4>Self-driving cars</h4><img src="/img/bad-driving.jpg" alt="A pile-up in a highway tunnel" /></div>
<div><h4>Efficient diagnoses</h4><img src="/img/bad-diagnosis.jpg" alt="IBM Watson's history" /></div>
</div>

<div class="mt-6">AI, like humans, sometimes makes the wrong decision.</div>

<div v-click class="callout mt-4">But a system that works at scale also fails at scale: things can go very wrong, very quickly.</div>

<div class="footline">[4] <i>What happened to Microsoft Tay AI chatbot?</i>, dailywireless.org (Tay, 2016)<br>[5] <i>Video shows 8-car pile-up after a Tesla allegedly using Full Self-Driving stopped in a highway tunnel</i>, Business Insider (2022)<br>[6] <i>IBM mashes up PowerAI and Watson machine learning stacks</i>, The Next Platform (2019)</div>

<style>
.story img { height: 150px; width: 100%; object-fit: cover; border-radius: 3px; border: 1px solid var(--line); }
</style>

<!--
Tay: Microsoft's Twitter chatbot learned from the users talking to it and was taken offline within a day (a feedback loop, which we meet again). Tesla: an eight-car pile-up in the San Francisco Bay Bridge tunnel, Thanksgiving 2022, after a car allegedly on Full Self-Driving braked. Watson: years of promises in oncology, then IBM sold Watson Health in 2022.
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

<div class="footline">[7] U.S. SEC, <i>In the Matter of Knight Capital Americas LLC</i>, order 34-70694, 2013.</div>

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
Sculley et al. [8] use exactly this case as their warning about <b>dead experimental code paths</b> in ML systems. Nothing here needed a neural network to go wrong. <b>ML systems are software</b>, and they fail like software first.
</div>

<div class="footline">[7] U.S. SEC, <i>In the Matter of Knight Capital Americas LLC</i>, order 34-70694, 2013.<br>[8] Sculley et al., <i>Hidden Technical Debt in Machine Learning Systems</i>, NeurIPS 2015.</div>

<!--
The point: dead experimental code + manual deploy + no review + an ignored signal. Every one has an ML twin: old experiment branches, model files copied by hand, no gate before deploy, monitoring nobody reads. (Sculley quotes $465M; the SEC order says more than $460M, which is what we show.) We will meet the manual deploy again in the game.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The duality</div>

# Developing ML is easy. Running it is hard.

<h4 class="mt-6">How we learn ML</h4>
<p>Courses and projects are a line, and most of the time goes into the model. The feedback is a grade or a paper.</p>

<div class="flex justify-center mt-8"><MLJourney variant="line" :width="860" /></div>

<div class="footline">[9] Full Stack Deep Learning, 2022, lecture 1 (redrawn).</div>

<!--
"Why do we focus on modelling? Because that is what we teach." Everyone in the room was trained on this picture.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · The duality</div>

# Developing ML is easy. Running it is hard.

<h4 class="mt-6">What ML does in the real world</h4>
<p>The model meets new data and people depend on it. The value is created after deployment, and what we learn there flows back into the data. It never stops.</p>

<div class="flex justify-center mt-2"><MLJourney variant="loop" :width="700" /></div>

<div class="footline" style="margin-top: 0.4rem">[9] Full Stack Deep Learning, 2022, lecture 1 (redrawn).</div>

<!--
The rest of the workshop is about the red box: deploy, monitor, and feeding what we see back into the data.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · ML is software</div>

# Most ML failures in production are not ML failures

<div class="grid grid-cols-[1fr_1.3fr] gap-10 mt-8 items-center">
<div class="text-center">
<div style="font-size: 4.2rem; font-weight: 700; color: var(--dtu); line-height: 1">60 / 96</div>
<div class="small mt-3">failures over a decade in one large Google<br>ML pipeline whose cause was <b>not</b> specific to ML</div>
</div>
<div>

Dependencies, configuration, deployment, permissions, resources, data plumbing: the problems of every software system.

<div class="mt-4">That is good news. We have decades of practice for these problems: version control, testing, automation, monitoring.</div>

<div class="callout mt-5">So first: treat ML as software. Then ask what is <i>different</i> about it.</div>

</div>
</div>

<div class="footline">[10] Papasian &amp; Underwood, <i>How ML Breaks</i>, 2020, as reported in Huyen, <i>Designing Machine Learning Systems</i>, O'Reilly 2022, ch. 8.</div>

<!--
This figure is from a primary-ish source (Google engineers reviewing their own incidents). Deliberately NOT using the "85% of models never reach production" style statistics: they come from surveys and talks and an analytical audience will challenge them.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Hidden technical debt</div>

# The model is the smallest part of an ML system

<div class="flex justify-center mt-8"><img src="/img/sculley-fig1.png" alt="Sculley et al. 2015, Figure 1: the small ML code box surrounded by much larger infrastructure boxes" style="width: 100%" /></div>

<div class="mt-8">The small black box is what we train. Everything around it is what we have to build, run and maintain so that the box is useful.</div>

<div class="footline">[8] Sculley et al., <i>Hidden Technical Debt in Machine Learning Systems</i>, NeurIPS 2015, Fig. 1.</div>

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

<div class="callout mt-7">Keep these four in mind: you will meet two of them again in the failure-mode game.</div>

<div class="footline">[8] Sculley et al., NeurIPS 2015. Examples rewritten for satellite-image triage.</div>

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

<div class="footline">Modules 2–4 take these on, one by one.</div>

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

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-4 items-center">
<div>

<p class="lede mb-3">Five ways an ML system differs from ordinary software</p>

<ul class="text-sm">
<li><b>Team:</b> data scientists and researchers, often not software engineers.</li>
<li><b>Development:</b> experimental. Many tries, most fail, and the winner must be rebuilt later.</li>
<li><b>Testing:</b> code tests are not enough. Data must be validated and models evaluated.</li>
<li><b>Deployment:</b> often not one model but a pipeline that retrains and redeploys it.</li>
<li><b>Production:</b> models decay as the data changes, even if nobody touches the code.</li>
</ul>

</div>
<div><img src="/img/ml-test-score.png" alt="Traditional system testing and monitoring compared with ML-based system testing and monitoring" class="rounded" style="max-height: 330px; margin: 0 auto" /></div>
</div>

<div class="footline">[11] Google Cloud, <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>.<br>[12] Breck et al., <i>The ML Test Score</i>, IEEE Big Data 2017 (figure after).</div>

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

<div class="footline">[11] Google Cloud, <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>.</div>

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

<div class="footline">[13] Shankar, Garcia, Hellerstein &amp; Parameswaran, <i>Operationalizing Machine Learning: An Interview Study</i>, 2022.</div>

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

<div class="callout mt-8">In this workshop, every tool is <b>one implementation of a capability</b>. The capability is what you take home; the tool is replaceable, and everything in the hands-ons is open source and runs offline.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · Which AI?</div>

# Classic ML, deep learning, LLMs: MLOps covers all three

<div class="grid grid-cols-3 gap-7 mt-6">
<div class="col">
<span class="tag">Classic ML</span>
<h4>Features and a fitted model</h4>
<p class="text-sm">Gradient boosting on network logs, a regression on sensor readings. Small, fast, trained in-house.</p>
</div>
<div class="col">
<span class="tag">Deep learning</span>
<h4>Learned from raw signals</h4>
<p class="text-sm">Images, audio, scanned documents. Our running example is one: a CNN on satellite tiles.</p>
</div>
<div class="col">
<span class="tag">LLMs and agents</span>
<h4>A pretrained model you steer</h4>
<p class="text-sm">Extraction, search, summaries, tools that call tools. Mostly prompted or fine-tuned, rarely trained from scratch.</p>
</div>
</div>

<div class="grid grid-cols-2 gap-10 mt-6">
<div class="col">
<h4>What carries over</h4>
<p class="text-sm">Version what goes in, record what came out, gate before release, monitor in production, roll back when it breaks.</p>
</div>
<div class="col">
<h4>What shifts with LLMs</h4>
<p class="text-sm">The prompt, the model version and the retrieval index are artefacts too. An eval set replaces a single accuracy number, and tokens make latency and cost first-class.</p>
</div>
</div>

<!--
Ties to the room: they use all three, often in one pipeline (OCR on images, then an LLM on the text). We teach with a CNN because it trains in minutes on a VPS, but every capability in the workshop applies to the other two columns. If someone asks about "LLMOps": same loop, different artefacts.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 1 · A working definition</div>

# A working definition, to be challenged

<div class="callout mt-8" style="font-size: 1.25rem; line-height: 1.5; padding: 1.1rem 1.4rem">
MLOps is the engineering practice of getting machine learning models into production and keeping them reliable there, by combining machine learning, software engineering and data engineering through <b>automation</b>, <b>versioning</b> and <b>monitoring</b>.
</div>

<div class="mt-6">This definition is deliberately incomplete. <b>In a moment you will write your own.</b></div>

<div class="footline">[14] Adapted and shortened from Kreuzberger, Kühl &amp; Hirschl, <i>Machine Learning Operations (MLOps): Overview, Definition, and Architecture</i>, IEEE Access 2023.</div>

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

# Three steps, 40 minutes

<ol class="steps mt-6">
<li><b>5 min · alone, in silence.</b> Write your own one-sentence definition of MLOps on a post-it, and stick it on the board. Don't sort them.</li>
<li><b>25 min · in your group.</b> Pick the prompts your group wants to talk about. Write your own answer first, then discuss. End by rewriting the working definition on the A3 sheet.</li>
<li><b>10 min · everyone.</b> I summarise what the board says; each group shares what it found.</li>
</ol>

<div class="callout mt-6">While you discuss, I sort the post-its on the board into clusters.</div>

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
<li>Done? Stick it on the board, anywhere</li>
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
No clustering by the room: people stick their post-it up and go straight back to their table.
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 2 · 25 min</div>

# Six prompts: pick what your group wants

<div class="prompts mt-4">
<div><b>A</b><p><b>What does "production" mean?</b> Where is the point at which a model's mistakes start to cost something?</p></div>
<div><b>B</b><p><b>The person who built the model leaves tomorrow.</b> What breaks first? What should they have left behind?</p></div>
<div><b>C</b><p><b>How would you know your model has got worse?</b> Assume nobody tells you, and the correct answers arrive weeks later, if ever.</p></div>
<div><b>D</b><p><b>A new model scores better than the one in use. Do you swap it in?</b> What would you check first, who would you ask, and how would you go back?</p></div>
<div><b>E</b><p><b>Do you handle classic ML, deep learning and LLMs differently?</b> What would you version, test and monitor for each, and what stays the same?</p></div>
<div><b>F</b><p><b>Who owns what?</b> Once a model is running, who is responsible for the data, the model, the service, and the decisions made from its output?</p></div>
</div>

<style>
.prompts { display: grid; gap: 0.55rem; }
.prompts > div { display: grid; grid-template-columns: 2rem 1fr; align-items: start; border-top: 1px solid var(--line); padding-top: 0.45rem; }
.prompts > div > b { color: var(--dtu); font-size: 1.2rem; line-height: 1.2; }
.prompts p { font-size: 0.92rem; }
</style>

<!--
The prompts are phrased so they can be answered in the abstract; nobody needs to describe their own system. Every table gets the same double-sided card (1-introduction/discussion-card.pdf): this slide on the front, the next one on the back.
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 2 · 25 min</div>

# In your group

<div class="grid grid-cols-[1fr_1.2fr] gap-10 mt-6">
<div>

<ol class="steps">
<li><b>Choose.</b> One prompt in depth, or several. Your own question is fine too.</li>
<li><b>2 min, alone:</b> jot down your own answer before anyone speaks.</li>
<li><b>Discuss.</b> Note what you agree on, and where you disagree.</li>
<li><b>Last 5 min:</b> rewrite the working definition on the A3 sheet. What would you add, remove or change?</li>
</ol>

</div>
<div>

#### The working definition

<div class="callout mt-2 text-sm">MLOps is the engineering practice of getting ML models into production and keeping them reliable there, by combining ML, software engineering and data engineering through automation, versioning and monitoring.</div>

<div class="small mt-5">Write on the A3 sheet which prompts you picked.</div>

</div>
</div>

<!--
Commit, then discuss: everybody writes before the group talks.
Nicki: cluster the post-its on the board while the groups work, and give each cluster a short name. Co-teacher: walk between the tables, then photograph the board once it is clustered.
At 10:05, call "5 minutes: rewrite the definition".
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · Step 3 · 10 min</div>

# What did we find?

<div class="grid grid-cols-2 gap-10 mt-8">
<div class="col">
<h4>The board</h4>
<p>Here is how I clustered your definitions. Which clusters are biggest? Would you move any post-it? Is anything missing that we would expect?</p>
</div>
<div class="col">
<h4>Your groups</h4>
<p>Which prompt did you pick, and what did you find? Then read your rewritten definition: what did you add, and what did you take out?</p>
</div>
</div>

<div class="callout mt-8">Keep the board up. We come back to it after the break, at 11:50, and again at the very end of the workshop tomorrow.</div>

<!--
Start with the board (about 3 min): walk through the clusters and their names, and ask the room whether anything is misplaced. Then the groups (about 7 min): one or two findings each, then their definition. If time is short, ask only for what a group added that nobody else did.
-->

---
class: px-12 py-9
---

<div class="kicker">Group discussion · What the literature says</div>

# The full definition

<div class="grid grid-cols-[1.25fr_1fr] gap-8 mt-5">
<div>

<p class="text-sm" style="line-height: 1.5">"MLOps is a paradigm, including aspects like best practices, sets of concepts, as well as a development culture when it comes to the end-to-end conceptualization, implementation, monitoring, deployment, and scalability of machine learning products. Most of all, it is an engineering practice that leverages three contributing disciplines: machine learning, software engineering (especially DevOps), and data engineering. MLOps is aimed at productionizing machine learning systems by bridging the gap between development (Dev) and operations (Ops)."</p>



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

<div class="footline">[14] Kreuzberger, Kühl &amp; Hirschl, <i>Machine Learning Operations (MLOps)</i>, IEEE Access 2023.</div>

<!--
Click: highlight what our working definition left out: people (collaboration, roles) and the loop (continuous training, feedback). Ask: which group caught it? What did groups add that is NOT in this list? (Those are the room's contributions worth keeping.)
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

<p>Before we go through the ring: here are the clusters from the board.</p>

<div class="mt-4"><b>Which stage of the ring does each cluster belong to?</b> Some will span several stages. Some may not fit anywhere: those are worth talking about.</div>

</div>
</div>

<!--
Before this slide: write the cluster names on post-its and place them around the printed ring on the board, moving them as the room suggests.
Discussion before telling: the room has already explored the problem, so this lecture refers back to it. 3–4 minutes. Typical: "automation" lands on Package/Deploy, "monitoring" on Monitor, "reproducibility" on the Development half; "collaboration"/"people" don't fit one stage, which is the point of the wall-of-confusion slide later.
-->

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · The ML lifecycle</div>

# Not our invention: independent sources draw a loop

<div class="tag mt-3">Microsoft, 2019: nine stages, with feedback loops</div>
<div class="flex justify-center mt-1"><AmershiStages :width="800" /></div>

<div class="grid grid-cols-2 gap-8 mt-1">
<div class="col">
<span class="tag">Interview study, 2022</span>
<p class="text-sm">Data collection and labelling → experimentation → evaluation and deployment → monitoring and response, and back again.</p>
</div>
<div class="col">
<span class="tag">Google</span>
<p class="text-sm">Data extraction and validation → preparation → training → evaluation → serving → monitoring, which triggers the pipeline again.</p>
</div>
</div>

<div class="callout mt-3">Different words, same shape. Practitioners converge on a <b>loop with feedback</b>, not a line.</div>

<div class="footline">[15] Amershi et al., <i>Software Engineering for Machine Learning: A Case Study</i>, ICSE-SEIP 2019, Fig. 1 (figure after).<br>[13] Shankar et al., <i>Operationalizing Machine Learning: An Interview Study</i>, 2022.<br>[11] Google Cloud, <i>MLOps: Continuous delivery and automation pipelines</i>.</div>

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

<div class="grid grid-cols-2 gap-10 mt-6">
<div class="col">
<h4>Artifact</h4>
<p>What a stage <b>produces</b> and hands to the next stage: a data version, a trained model, an evaluation report, a container image.</p>
</div>
<div class="col">
<h4>Metadata</h4>
<p>What must be <b>recorded</b> about how the artifact was made: which inputs, which code, which settings, when, by whom, with what result.</p>
</div>
</div>

<div class="handoff mt-7">
<span class="stage">Train</span><span class="arr">→</span>
<div class="artifact"><b>model v7</b><span>the artifact</span>
<div class="meta">run 42 · data v3 · code a1f9c · lr 0.01 · test acc 0.91 · 25 Nov, Nicki</div></div>
<span class="arr">→</span><span class="stage">Evaluate</span>
</div>

<style>
.handoff { display: flex; align-items: center; justify-content: center; gap: 0.8rem; }
.handoff .stage { background: #e4dcd2; border-radius: 999px; padding: 0.5rem 1.1rem; font-weight: 600; }
.handoff .arr { color: var(--muted); font-size: 1.4rem; }
.handoff .artifact { position: relative; border: 1.5px solid var(--ink); background: white; border-radius: 4px; padding: 0.5rem 1rem 0.6rem; text-align: center; }
.handoff .artifact > span { display: block; font-size: 0.72rem; color: var(--muted); }
.handoff .meta { margin-top: 0.45rem; font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; background: rgba(153,0,0,0.08); border: 1px dashed var(--dtu); color: var(--dtu); padding: 0.2rem 0.5rem; border-radius: 3px; }
</style>

<div class="callout mt-7">An artifact without metadata is a file nobody can trust. Most of what goes wrong in ML is a missing piece of metadata.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Running example</div>

# Our running example: satellite-image triage

<div class="tiles mt-4">
<figure><img src="/img/eurosat/AnnualCrop.png" /><figcaption>Annual crop</figcaption></figure>
<figure><img src="/img/eurosat/Forest.png" /><figcaption>Forest</figcaption></figure>
<figure><img src="/img/eurosat/HerbaceousVegetation.png" /><figcaption>Herbaceous veg.</figcaption></figure>
<figure><img src="/img/eurosat/Highway.png" /><figcaption>Highway</figcaption></figure>
<figure><img src="/img/eurosat/Industrial.png" /><figcaption>Industrial</figcaption></figure>
<figure><img src="/img/eurosat/Pasture.png" /><figcaption>Pasture</figcaption></figure>
<figure><img src="/img/eurosat/PermanentCrop.png" /><figcaption>Permanent crop</figcaption></figure>
<figure><img src="/img/eurosat/Residential.png" /><figcaption>Residential</figcaption></figure>
<figure><img src="/img/eurosat/River.png" /><figcaption>River</figcaption></figure>
<figure><img src="/img/eurosat/SeaLake.png" /><figcaption>Sea/lake</figcaption></figure>
</div>

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-5">
<div>

<p>Image tiles arrive from a satellite. A model sorts each tile into one of these 10 land-use classes, so analysts can look at the right tiles first.</p>

<ul class="mt-3">
<li><b>EuroSAT:</b> 27,000 Sentinel-2 tiles, 64 × 64 pixels, RGB</li>
<li><b>Model:</b> a small CNN that trains on a CPU in minutes</li>
<li>We carry this one project through all four modules</li>
</ul>

</div>
<div>

<div class="callout"><b>Why this example?</b><br>New imagery keeps arriving, sensors and seasons change, and analysts correct the model. It needs the whole loop.</div>



</div>
</div>

<div class="footline">[16] Helber et al., <i>EuroSAT</i>, IEEE JSTARS 2019.</div>

<style>
.tiles { display: grid; grid-template-columns: repeat(10, 1fr); gap: 0.5rem; }
.tiles figure { margin: 0; }
.tiles img { width: 100%; aspect-ratio: 1; border-radius: 3px; }
.tiles figcaption { font-size: 0.62rem; color: var(--muted); text-align: center; margin-top: 0.2rem; line-height: 1.2; }
</style>

---
clicks: 9
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Around the ring</div>

# The triage model, stage by stage

<div class="grid grid-cols-[0.7fr_1.5fr] gap-4 mt-2 items-center">
<div class="flex justify-center">
<LifecycleRing :size="260" :active="['Data','Experiment','Train','Evaluate','Package','Deploy','Monitor','Feedback'][$clicks - 1] ?? null" center="EuroSAT triage" />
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
.ring-walk { font-size: 0.8rem; line-height: 1.3; }
.ring-walk th { font-size: 0.66rem; text-transform: uppercase; letter-spacing: 0.06em; color: var(--dtu); padding: 0.15rem 0.4rem; }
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

<div class="footline">[11] After Google Cloud, <i>MLOps: Continuous delivery and automation pipelines</i>.</div>

</div>
<div>

#### Lineage

<div class="mt-1">The recorded links from a model version back to everything that made it.</div>

<div class="lineage mt-4">
<span class="tag solid">prediction</span><span>→</span><span class="tag">model version</span><span>→</span><span class="tag">run</span><span>→</span>
<span class="tag">code version</span><span class="tag">data version</span><span class="tag">configuration</span><span class="tag">environment</span>
</div>

<div class="callout mt-5 text-sm">Lineage is what answers "why did the model say that, six months ago?"</div>

</div>
</div>

<style>
.lineage { display: flex; flex-wrap: wrap; gap: 0.35rem; align-items: center; }
.lineage .tag { margin: 0; }
</style>

<!--
Lineage is Module 2's second hands-on. Groups that picked prompt B (the builder leaves) usually came up with part of this list.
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
<li>Does it do as well on <b>recent data</b> as on the test set?</li>
</ul>
</div>
<div class="flex justify-center"><LifecycleRing :size="200" active="Evaluate" :halves="false" center="" /></div>
</div>

<div class="callout mt-7">A check that runs automatically every time, and can say no, is a <b>quality gate</b>. Module 4 builds one.</div>

<div class="footline">[11] After Google Cloud, <i>MLOps: Continuous delivery and automation pipelines</i>.<br>[13] Shankar et al., <i>Operationalizing Machine Learning: An Interview Study</i>, 2022.</div>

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

<div class="callout mt-4 text-sm">Groups that picked prompt F: who did you put on each side of the wall? One person can hold several roles; every role needs an owner.</div>

</div>
</div>

<div class="footline">[14] Roles from Kreuzberger, Kühl &amp; Hirschl, <i>Machine Learning Operations (MLOps)</i>, IEEE Access 2023.</div>

---
class: px-12 py-9
---

<div class="kicker">Lecture 2 · Monitor</div>

# Drift: when the world moves and the model doesn't

<div class="grid grid-cols-3 gap-7 mt-5">
<div class="col">
<h4>Covariate shift</h4>
<p class="text-sm mb-2">The <b>inputs</b> change.</p>
<p class="text-sm muted">The provider recalibrates its sensor, or winter arrives: tiles look different, but the classes mean the same.</p>
<div class="dpic"><img src="/img/eurosat/shift-before.png" /><span>→</span><img src="/img/eurosat/shift-after.png" /><em>Forest, before and after</em></div>
</div>
<div class="col">
<h4>Label shift</h4>
<p class="text-sm mb-2">The <b>class mix</b> changes.</p>
<p class="text-sm muted">The satellite starts covering a coastal region: far more "Sea/lake" and "River" tiles than in training.</p>
<div class="bars">
<div class="row"><span>Training</span><div class="bar"><i style="width: 18%" class="water"></i><i style="width: 82%"></i></div></div>
<div class="row"><span>Now</span><div class="bar"><i style="width: 55%" class="water"></i><i style="width: 45%"></i></div></div>
<em><b class="sw"></b> Sea/lake + River &nbsp; <b class="sw o"></b> other classes</em>
</div>
</div>
<div class="col">
<h4>Concept shift</h4>
<p class="text-sm mb-2">The <b>meaning</b> changes.</p>
<p class="text-sm muted">Analysts decide that solar farms on fields now count as "Industrial". Same tiles, new right answer.</p>
<div class="dpic"><img src="/img/eurosat/AnnualCrop.png" /><div class="relabel"><s>Annual crop</s><b>Industrial</b></div></div>
</div>
</div>

<style>
.dpic { display: flex; align-items: center; gap: 0.5rem; margin-top: 0.7rem; flex-wrap: wrap; }
.dpic img { width: 72px; height: 72px; border-radius: 3px; }
.dpic > span { color: var(--muted); font-size: 1.2rem; }
.dpic em, .bars em { width: 100%; font-size: 0.68rem; color: var(--muted); }
.relabel { display: flex; flex-direction: column; font-size: 0.85rem; }
.relabel s { color: var(--muted); }
.relabel b { color: var(--dtu); }
.bars { margin-top: 0.7rem; display: grid; gap: 0.35rem; }
.bars .row { display: grid; grid-template-columns: 4rem 1fr; align-items: center; font-size: 0.72rem; }
.bars .bar { display: flex; height: 16px; border-radius: 3px; overflow: hidden; }
.bars i { background: #e4dcd2; }
.bars i.water { background: #4a7fa8; }
.bars .sw { display: inline-block; width: 9px; height: 9px; background: #4a7fa8; border-radius: 2px; }
.bars .sw.o { background: #e4dcd2; }
</style>

<div class="callout mt-6">None of these crash anything. Accuracy drops quietly, and labels to prove it often arrive late. Module 3 is about seeing it anyway.</div>

<div class="footline">[10] After Huyen, <i>Designing Machine Learning Systems</i>, O'Reilly 2022, ch. 8.</div>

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

<div class="footline">[8] Sculley et al., <i>Hidden Technical Debt in Machine Learning Systems</i>, NeurIPS 2015.</div>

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

<div class="ladder mt-4">
<div class="step" style="--h: 56%"><span class="tag solid">Level 0</span><h4>No MLOps</h4><p>Everything by hand. People work in silos; one model file is handed over.</p></div>
<div class="step" style="--h: 65%"><span class="tag solid">Level 1</span><h4>DevOps but no MLOps</h4><p>The application is built and released automatically. The model is still handed over by hand.</p></div>
<div class="step" style="--h: 74%"><span class="tag solid">Level 2</span><h4>Automated training</h4><p>Training is scripted, tracked and reproducible. Releases are manual but easy.</p><div class="mod">Module 2</div></div>
<div class="step" style="--h: 83%"><span class="tag solid">Level 3</span><h4>Automated model deployment</h4><p>CI/CD releases tested models; traceable from deployment back to the data.</p><div class="mod">Module 4</div></div>
<div class="step" style="--h: 92%"><span class="tag solid">Level 4</span><h4>Full MLOps, automated operations</h4><p>Production metrics trigger retraining automatically.</p><div class="mod">Modules 3 + 4</div></div>
</div>

<div class="callout mt-5 text-sm">Most teams start at level 0 or 1, and that is fine. Organisations often sit at several levels at once. The goal is not a level; it is knowing which of your gaps hurts most.</div>

<div class="footline">[17] Microsoft, <i>Machine learning operations maturity model</i>, Azure Architecture Center.</div>

<style>
.ladder { display: grid; grid-template-columns: repeat(5, 1fr); gap: 0.6rem; align-items: end; height: 265px; }
.ladder .step { height: var(--h); background: var(--tint); border-top: 3px solid var(--dtu); border-radius: 3px 3px 0 0; padding: 0.5rem 0.6rem; position: relative; }
.ladder .step h4 { margin: 0.35rem 0 0.25rem; font-size: 0.68rem; line-height: 1.2; }
.ladder .step p { font-size: 0.68rem; line-height: 1.3; }
.ladder .mod { position: absolute; bottom: 0.4rem; left: 0.6rem; font-size: 0.62rem; font-weight: 600; color: var(--dtu); }
</style>

<!--
Microsoft's five levels. The workshop climbs them: Module 2 (reproducible, tracked training) is level 2; Module 4's quality gate and automated release is level 3; Module 3's monitoring plus Module 4's retraining trigger is what level 4 needs.
Notebooks are the right tool for exploring data; level 0 means the notebook IS the pipeline.
Ask: hands up for where your team is today. Expect most at 0 or 1, and different answers from people in the same organisation.
-->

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

<div class="kicker">Failure-mode game · Plan</div>

# Four steps, 40 minutes

<ol class="steps mt-6">
<li><b>5 min · setup.</b> The rules, then one sheet and a few post-its per table.</li>
<li><b>18 min · at your table.</b> Place the six cards: one stage and one capability each, written on the sheet and on a post-it per card. Keep the post-its hidden.</li>
<li><b>14 min · everyone.</b> All post-its go on the board at once. We start with the card the room disagrees on most, re-vote, then go through our take on each card.</li>
<li><b>3 min · where we go from here.</b> Which module covers which card.</li>
</ol>

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · How it works</div>

# One sheet per table, six cards

<div class="grid grid-cols-[1.2fr_1fr] gap-10 mt-6">
<div>

<ol class="steps">
<li>Every table gets the <b>same sheet</b>: six things that went wrong with the triage model.</li>
<li>For each card, agree on the <b>stage</b> of the ring where it went wrong (1–8), and the one <b>capability</b> (A–J) that would have prevented it. Write both on the sheet.</li>
<li>Write one <b>post-it per card</b>: card number and capability letter, e.g. <i>1 · C</i>. Keep them at your table.</li>
<li><b>Reveal:</b> when I call it, every table sticks its post-its on the ring on the board, at the stage it chose. All at once.</li>
</ol>

</div>
<div>

<div class="callout"><b>18 minutes</b> for six cards, about 3 per card. Argue at your table: you only get one answer per card.</div>

<div class="small mt-5">There is no single right answer. What we are after is <b>where tables disagree</b>.</div>

<div class="small mt-5">Remember the four kinds of debt: entanglement, hidden feedback loops, undeclared consumers, changes in the external world.</div>

</div>
</div>

<!--
Timing (40 min): 5 setup → 18 placing → 14 debrief (reveal on the board, re-vote on the most contested card, our take: about 1.5 min per card) → 3 module reveal. Do NOT cut the debrief: that is where the learning is.
Hand out the sheets (1-introduction/failure-mode-cards.pdf, double-sided) and a few post-its per table during this slide. The A3 ring must already hang on the board, with room around each stage.
-->

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Play · 18 min</div>

# Place the six cards

<div class="grid grid-cols-[1fr_1.1fr] gap-8 mt-3 items-center">
<div class="flex justify-center"><img src="/img/ring-numbered.svg" alt="The lifecycle ring with numbered stages" style="width: 380px; height: 380px; max-width: none" /></div>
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

<!--
Leave this slide up while tables work. Walk between tables. Call the time at 9 minutes (halfway: three cards should be done) and with 3 minutes left; at the end, ask everyone to have their post-its ready, then call the reveal.
-->

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Reveal</div>

# Where did the room disagree?

<ol class="steps mt-6">
<li><b>Everyone at once:</b> stick your post-its on the ring on the board.</li>
<li><b>The most spread-out card first.</b> One table from each side: why did you put it there?</li>
<li><b>Re-vote by show of hands:</b> who would move their post-it now, and why?</li>
<li>Then our take on each card: one answer, not the only right one.</li>
</ol>

<div class="callout mt-6">Disagreement is the useful part: a failure often starts at one stage and could be caught at another.</div>

<!--
Co-teacher: photograph the board before anyone moves a post-it, and note the most contested card and how many hands moved (room record, section 4).
-->

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Our take · Card 1</div>

# Which model was that?

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-center">
<div>

<p class="muted text-sm">In March the model hit 91%. Today nobody can rebuild it: the training subset, the seed and the learning rate were never written down.</p>

<div v-click class="mt-5">
<div class="take"><span class="tag solid">Stage 2 · Experiment</span><span class="tag solid">C · Experiment tracking</span><span class="tag">Module 2</span></div>
<p class="mt-3">The run happened, but nothing recorded what made it. Tracking writes the configuration, data version, code version and seed down for every run, automatically.</p>
<p class="small mt-3">Also fair: A, data versioning (the subset). This afternoon you build both.</p>
</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="340" :active="$clicks >= 1 ? 'Experiment' : null" :halves="false" center="" /></div>
</div>

<style>
.take { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.take .tag { margin: 0; font-size: 0.8rem; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Our take · Card 2</div>

# New sensor, same model

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-center">
<div>

<p class="muted text-sm">The imagery provider recalibrates its sensor, and tiles arrive slightly brighter. For six weeks the model labels far more tiles "Industrial", and nobody notices.</p>

<div v-click class="mt-5">
<div class="take"><span class="tag solid">Stage 7 · Monitor</span><span class="tag solid">G · Input drift monitoring</span><span class="tag">Module 3</span></div>
<p class="mt-3">Nothing crashed, so nothing alerted. Comparing incoming tiles, and the mix of predictions, with the training data would have flagged it within days. A change in the external world.</p>
<p class="small mt-3">Also fair: H, performance monitoring, but the labels to measure accuracy arrive late.</p>
</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="340" :active="$clicks >= 1 ? 'Monitor' : null" :halves="false" center="" /></div>
</div>

<style>
.take { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.take .tag { margin: 0; font-size: 0.8rem; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Our take · Card 3</div>

# Trusted too much

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-center">
<div>

<p class="muted text-sm">Analysts stop correcting the model's "River" predictions because it is usually right. The uncorrected labels feed the next retraining, and the errors grow.</p>

<div v-click class="mt-5">
<div class="take"><span class="tag solid">Stage 8 · Feedback</span><span class="tag solid">I · Feedback &amp; relabelling process</span><span class="tag">Module 3</span></div>
<p class="mt-3">A hidden feedback loop: the model's own output becomes its training data. The Feedback stage needs a rule, such as a random sample that is always checked, not just a pipe back to Data.</p>
<p class="small mt-3">Also fair: B, data validation on the new labels before retraining.</p>
</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="340" :active="$clicks >= 1 ? 'Feedback' : null" :halves="false" center="" /></div>
</div>

<style>
.take { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.take .tag { margin: 0; font-size: 0.8rem; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Our take · Card 4</div>

# The backlog

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-center">
<div>

<p class="muted text-sm">A collection of 2 million new tiles arrives at once. Inference on the single CPU server will take nine days, but the analysts need results this week.</p>

<div v-click class="mt-5">
<div class="take"><span class="tag solid">Stage 6 · Deploy</span><span class="tag solid">J · Scalable compute</span><span class="tag">Module 4</span></div>
<p class="mt-3">Inference has to scale with the data. Before adding machines: batch the predictions and make each one cheaper, then run more copies.</p>
<p class="small mt-3">Tomorrow afternoon: which of the four scale axes is this, and where does it stop?</p>
</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="340" :active="$clicks >= 1 ? 'Deploy' : null" :halves="false" center="" /></div>
</div>

<style>
.take { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.take .tag { margin: 0; font-size: 0.8rem; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Our take · Card 5</div>

# Copied by hand

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-center">
<div>

<p class="muted text-sm">Deploying means copying model.pt to the server by hand. One Friday the wrong file is copied, and an untested model serves predictions all weekend.</p>

<div v-click class="mt-5">
<div class="take"><span class="tag solid">Stage 5 · Package</span><span class="tag solid">F · Automated build &amp; deploy (CI/CD)</span><span class="tag">Module 4</span></div>
<p class="mt-3">Knight Capital again, this morning's story: a manual deploy that nobody checked. An automated pipeline tests the model and ships exactly the version that passed.</p>
<p class="small mt-3">Also fair: E, model registry, so "the right file" has a name and a version.</p>
</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="340" :active="$clicks >= 1 ? 'Package' : null" :halves="false" center="" /></div>
</div>

<style>
.take { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.take .tag { margin: 0; font-size: 0.8rem; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Failure-mode game · Our take · Card 6</div>

# Renamed folder

<div class="grid grid-cols-[1.25fr_1fr] gap-10 mt-5 items-center">
<div>

<p class="muted text-sm">The data team renames the folder "HerbaceousVegetation" to "Herbaceous". The training pipeline silently drops the class and trains a 9-class model.</p>

<div v-click class="mt-5">
<div class="take"><span class="tag solid">Stage 1 · Data</span><span class="tag solid">B · Data validation</span><span class="tag">Module 2</span></div>
<p class="mt-3">An upstream change nobody announced, and a pipeline that failed silently. A data check that expects exactly 10 classes refuses the data instead of training on it.</p>
<p class="small mt-3">Also fair: A, data versioning: the change shows up as a new data version that differs from the last one.</p>
</div>

</div>
<div class="flex justify-center"><LifecycleRing :size="340" :active="$clicks >= 1 ? 'Data' : null" :halves="false" center="" /></div>
</div>

<style>
.take { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.take .tag { margin: 0; font-size: 0.8rem; }
</style>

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
Connect each module to the cards just played: "Which model was that?" → Module 2; "Renamed folder" → Module 2 too (data checks); "New sensor, same model" and "Trusted too much" → Module 3; "The backlog" and "Copied by hand" → Module 4, which ends with automating the whole loop.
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

<div class="kicker">Wrap-up · A tool to take home</div>

# The MLOps canvas: one page for one ML system

<div class="grid grid-cols-[1.75fr_1fr] gap-8 mt-4 items-center">
<div><img src="/img/mlops-canvas.png" alt="The Machine Learning Operations Canvas: six columns, Problem, Data, Model, Operations, Monitoring and Risk" class="rounded border" /></div>
<div>

<ul class="text-sm">
<li><b>Six columns</b>, from the problem to the risks: Problem, Data, Model, Operations, Monitoring, Risk.</li>
<li>Fill it in for a system you run or plan. <b>The boxes you can't fill are your gaps.</b></li>
<li>The ring from this morning lives in the middle: Data → Model → Operations → Monitoring, and back.</li>
</ul>

<div class="callout mt-4 text-sm">It's in your printed handout and in <code>handouts/mlops-canvas.pdf</code>.</div>

</div>
</div>

<div class="footline">[18] Skafte Detlefsen, <i>Machine Learning Operations Canvas</i> (v1.1), DTU course 02476, Apache 2.0.</div>

<!--
Show, don't fill in: 1–2 minutes. It pairs with the take-home worksheet: the worksheet maps a workflow onto the ring, the canvas describes the whole system.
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

<ol class="text-xs sources mt-4">
<li>[1] OpenAI. ChatGPT. https://chatgpt.com/</li>
<li>[2] NVIDIA. <i>Drive Labs: panoptic segmentation</i>. https://blogs.nvidia.com/blog/drive-labs-panoptic-segmentation/</li>
<li>[3] Innovation Hub HK. <i>AIXChest X-ray screening with AI</i>. https://www.innovationhub.hk/article/aixchest-x-ray-screening-with-ai</li>
<li>[4] <i>What happened to Microsoft Tay AI chatbot?</i> https://dailywireless.org/internet/what-happened-to-microsoft-tay-ai-chatbot/</li>
<li>[5] <i>Video shows 8-car pileup after a Tesla allegedly using Full Self-Driving stopped in a highway tunnel</i>. Business Insider. https://www.businessinsider.nl/video-shows-8-car-pileup-after-a-tesla-allegedly-using-full-self-driving-stopped-in-a-highway-tunnel/</li>
<li>[6] <i>IBM mashes up PowerAI and Watson machine learning stacks</i>. The Next Platform, 14 Feb 2019. https://www.nextplatform.com/2019/02/14/ibm-mashes-up-powerai-and-watson-machine-learning-stacks/</li>
<li>[7] U.S. Securities and Exchange Commission. Press release 2013-222 and administrative order, Release No. 34-70694, <i>In the Matter of Knight Capital Americas LLC</i>, 2013.</li>
<li>[8] Sculley, D. et al. <i>Hidden Technical Debt in Machine Learning Systems</i>. NeurIPS 2015.</li>
<li>[9] Full Stack Deep Learning 2022. <i>Lecture 1: Course vision and when to use ML</i>. https://fullstackdeeplearning.com/course/2022/lecture-1-course-vision-and-when-to-use-ml/</li>
</ol>

<style>
.sources { list-style: none !important; margin-left: 0 !important; padding: 0; }
.sources li { list-style: none; margin-left: 0 !important; margin-bottom: 0.3rem; }
</style>

---
class: px-12 py-9
---

<div class="kicker">Module 1 · Sources</div>

# Sources (continued)

<ol class="text-xs sources mt-4">
<li>[10] Huyen, C. <i>Designing Machine Learning Systems</i>. O'Reilly, 2022, ch. 8 (citing Papasian &amp; Underwood, <i>How ML Breaks</i>, 2020).</li>
<li>[11] Google Cloud. <i>MLOps: Continuous delivery and automation pipelines in machine learning</i>. Cloud Architecture Center.</li>
<li>[12] Breck, E. et al. <i>The ML Test Score: A Rubric for ML Production Readiness and Technical Debt Reduction</i>. IEEE Big Data 2017.</li>
<li>[13] Shankar, S., Garcia, R., Hellerstein, J. M. &amp; Parameswaran, A. G. <i>Operationalizing Machine Learning: An Interview Study</i>. arXiv:2209.09125, 2022.</li>
<li>[14] Kreuzberger, D., Kühl, N. &amp; Hirschl, S. <i>Machine Learning Operations (MLOps): Overview, Definition, and Architecture</i>. IEEE Access, 2023.</li>
<li>[15] Amershi, S. et al. <i>Software Engineering for Machine Learning: A Case Study</i>. ICSE-SEIP 2019.</li>
<li>[16] Helber, P. et al. <i>EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification</i>. IEEE JSTARS, 2019.</li>
<li>[17] Microsoft. <i>Machine learning operations maturity model</i>. Azure Architecture Center.</li>
<li>[18] Skafte Detlefsen, N. <i>Machine Learning Operations Canvas</i> (v1.1). DTU course 02476 Machine Learning Operations. Apache 2.0. https://skaftenicki.github.io/dtu_mlops/</li>
</ol>

<style>
.sources { list-style: none !important; margin-left: 0 !important; padding: 0; }
.sources li { list-style: none; margin-left: 0 !important; margin-bottom: 0.3rem; }
</style>
