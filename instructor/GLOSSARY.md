# MLOps Workshop

A two-day MLOps workshop, built around the motto "Build something better before building more".

## Structure

**Workshop day**:
One of the two days, each with a theme from the motto: Day 1 is **Better**, Day 2 is **More**.
_Avoid_: Session

**Module**:
One of the four 3-hour teaching blocks (Introduction, Reproducibility, Monitoring, Scalability), two per workshop day.
_Avoid_: Lecture, session, track

**Day overview**:
The one-page description of both workshop days and their modules sent to participants ahead of the workshop.
_Avoid_: Agenda, syllabus

## Exercises

**Running example**:
The single small ML project, built on one well-known dataset, that is carried through all four modules.
_Avoid_: Demo project, toy example

**In-room exercise**:
Hands-on or group work done during a module.
_Avoid_: Lab

**Take-home exercise**:
An optional exercise per module that participants can do after the day; every module has one.
_Avoid_: Homework, assignment

**Participant VPS**:
The personal virtual machine each participant reaches through ThinLinc web access to do exercises.
_Avoid_: Workstation, sandbox

## Shared figures and materials

**Lifecycle ring**:
The recurring figure of the ML lifecycle as a closed loop (Data, Experiment, Train, Evaluate, Package, Deploy, Monitor, Feedback), with a Development half and an Operations half; every module points back to it.
_Avoid_: Pipeline diagram, ML workflow

**Vocabulary sheet**:
The one-page, participant-facing list of MLOps terms established in Module 1 and amended with the room's additions. It is course content, not this glossary.
_Avoid_: Glossary, cheat sheet

**Failure-mode game**:
The Module 1 in-room exercise in which groups place failure scenarios from the running example on the lifecycle ring and choose the capability that would prevent each.
_Avoid_: Quiz

**Working definition**:
The deliberately incomplete one-sentence definition of MLOps that ends Module 1's first lecture; the tables rewrite it, and it leaves out people and the feedback loop so the room has something to catch.
_Avoid_: Official definition

**Room record**:
The typed-up record of what the room produced in Module 1 (post-it clusters, rewritten definitions, game result, new terms), kept in `instructor/notes/1-room-record.md` and revisited in the Module 4 wrap-up.
_Avoid_: Minutes, notes

## Introduction

**Artifact**:
What a stage of the lifecycle ring produces and hands to the next stage, such as a data version, a model version, an evaluation report or a container image.
_Avoid_: Output, deliverable

**Metadata**:
What is recorded about how an artifact was made: its inputs, code version, configuration, times and results. Lineage is built from it.
_Avoid_: Logs (those are one source of it)

**Model version**:
One specific trained model, traceable to the run that produced it; "the model" names the idea, a model version the file.
_Avoid_: Model (when one specific trained file is meant), checkpoint

## Data

**Bronze layer**:
Data exactly as it arrived, never modified after landing; the fixed starting point everything else is derived from.
_Avoid_: Raw layer, landing zone

**Silver layer**:
Data derived from the bronze layer by cleaning and validating it.
_Avoid_: Clean data, processed data

**Gold layer**:
Data derived from the silver layer into the form a model trains on.
_Avoid_: Features, training set

**Data pipeline**:
The versioned code that derives the silver and gold layers from the bronze layer. Derived data is versioned through the pipeline and its bronze input, not stored as versions itself.
_Avoid_: Preprocessing script, ETL job

**Batch**:
One delivery of data landing in the bronze layer; batches arrive over time, are appended, and are never modified once landed.
_Avoid_: Chunk, drop, upload

**Data version**:
The identity of the data a model was trained on: the set of bronze batches it used (by their hashes) together with the data pipeline version that derived silver and gold from them.
_Avoid_: Dataset version, data snapshot

## Reproducibility

**Repeatability**:
The same person, with the same setup, obtains the same result again.
_Avoid_: Reproducibility (when only the original setup is involved)

**Reproducibility**:
Someone else, using only what was handed over, obtains the same result within a stated tolerance.
_Avoid_: Replicability

**Provenance**:
The question of where a result came from: which code, data, configuration, environment and randomness produced it.
_Avoid_: Lineage (for the question itself)

**Lineage**:
The recorded links that answer provenance, from a model version back to its run, code version, data version, configuration and environment.
_Avoid_: Audit trail, history

## Monitoring

**Monitoring layer**:
One of the four levels at which a running ML system is watched: system (the machine), service (requests, latency, errors), data (the inputs) and model (the predictions and, once labels arrive, their correctness).
_Avoid_: Monitoring type, metric category

**Production window**:
A span of the inputs and predictions a deployed model version has seen, compared as a whole against reference data.
_Avoid_: Batch (that is a bronze delivery), production data, live data

**Reference data**:
The data a production window is compared against: the model version's own training data, located through its lineage.
_Avoid_: Baseline data, training distribution

**Drift**:
A change between reference data and a production window: in the inputs (covariate shift), in the class mix (label shift), or in the relation between inputs and labels (concept shift).
_Avoid_: Data decay, model rot

**Label lag**:
The delay between a prediction and the arrival of the ground-truth label that shows whether it was right; until the label arrives, only proxies can be monitored.
_Avoid_: Feedback delay, ground-truth gap

## Scalability

**Axis of scale**:
One of the four directions in which an ML workflow grows: more runs, more data, more users (requests), and more change (new data, code and people arriving over time). Each axis stops scaling at its own bottleneck.
_Avoid_: Scaling dimension, scaling type

**Run**:
One execution of training with a fixed configuration, data version and code version; the unit that lineage points back to from a model version.
_Avoid_: Experiment (for a single execution), job, trial

**Experiment**:
A named group of runs that answer one question, such as "which learning rate works for the gold layer?".
_Avoid_: Run (for the group), project, study

**Sweep**:
Many runs launched together over a space of configurations.
_Avoid_: Grid search (that is one kind of sweep), study, batch (that is a bronze delivery)

**Hyperparameter optimisation (HPO)**:
A sweep in which each new configuration is chosen from the results of the runs before it, rather than fixed in advance.
_Avoid_: Tuning, AutoML

**Holdout set**:
A fixed set of labelled data that is never trained on and never changes, so model versions trained on different data versions can be compared on the same yardstick.
_Avoid_: Test set (that one changes with each data version), validation set, gate set

**Quality gate**:
An automated check a candidate model version must pass before it is promoted, such as performing at least as well as the current production model version on the holdout set.
_Avoid_: Acceptance test, threshold check
