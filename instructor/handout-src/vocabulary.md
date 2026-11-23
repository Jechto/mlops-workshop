# Vocabulary sheet

MLOps Workshop · 25–26 November 2026 · the words we use for both days. This side: Module 1. Overleaf: the terms each later module adds, and the room's additions.

<div class="ring-row" markdown="1">

<img src="lifecycle-ring.svg" alt="The lifecycle ring: Data, Experiment, Train, Evaluate, Package, Deploy, Monitor, Feedback, back to Data">

<div markdown="1">

**Lifecycle ring.** The ML lifecycle as a closed loop: **Data → Experiment → Train → Evaluate → Package → Deploy → Monitor → Feedback → back to Data**. The first four stages are the *Development* half, the last four the *Operations* half. Real-world ML is a loop, not a line.

**MLOps (working definition).** The engineering practice of getting machine learning models into production and keeping them reliable there, by combining machine learning, software engineering and data engineering through automation, versioning and monitoring. *Deliberately incomplete: see the room's version overleaf.*

</div>
</div>

## Things we produce and record

| | |
|---|---|
| **Artifact** | What a stage of the ring produces and hands on: a data version, a model version, an evaluation report, a container image. |
| **Metadata** | What is recorded about how an artifact was made: inputs, code version, configuration, times, who, results. |
| **Run** | One execution of training with a fixed configuration, data version and code version. |
| **Experiment** | A named group of runs that answer one question ("which learning rate works best?"). |
| **Model** vs. **model version** | *The model* is the idea ("the triage classifier"). A *model version* is one specific trained file, traceable to the run that made it. |
| **Data version** | Exactly which data a model version was trained on, so it can be found again. |
| **Lineage** | The recorded links from a model version back to its run, code version, data version, configuration and environment. Answers "where did this result come from?" |

## Running it

| | |
|---|---|
| **Pipeline** | Automated, versioned steps that turn data into a model version, and can be rerun. |
| **Quality gate** | An automated check a new model version must pass before it is used, e.g. "at least as good as the live one on the holdout set". |
| **Deployment** | Making a model version available to its users, and knowing which version is live where. |
| **Production** | Wherever a model's mistakes start to cost something because someone depends on its output. |
| **Monitoring** | Watching a running model: the machine, the service, the incoming data, and the predictions. |
| **Drift** | The data in production moving away from the training data: the inputs (*covariate shift*), the class mix (*label shift*) or the meaning of the labels (*concept shift*). |
| **Continuous training** | Retraining and redeploying automatically when new data arrives or performance drops. New in ML; DevOps has no equivalent. |

<div style="page-break-before: always"></div>

## Module 2 · Reproducibility

| | |
|---|---|
| **Repeatability** | The same person, with the same setup, gets the same result again. |
| **Reproducibility** | Someone else, using only what was handed over, gets the same result within a stated tolerance. |
| **Provenance** | The question of where a result came from: which code, data, configuration, environment and randomness produced it. Lineage is the recorded answer. |
| **Batch** | One delivery of data. Batches arrive over time, are appended, and are never modified once landed. |
| **Bronze · silver · gold layer** | Data exactly as it arrived, never modified (bronze); cleaned and validated (silver); in the form the model trains on (gold). |
| **Data pipeline** | The versioned code that derives silver and gold from bronze. A **data version** is then the bronze batches used (by their hashes) plus the pipeline version. |

## Module 3 · Monitoring

| | |
|---|---|
| **Monitoring layer** | One of four levels a running ML system is watched at: system (the machine), service (requests, latency, errors), data (the inputs) and model (the predictions, and their correctness once labels arrive). |
| **Production window** | A span of the inputs and predictions a deployed model version has seen, compared as a whole against reference data. |
| **Reference data** | What a production window is compared against: the model version's own training data, found through its lineage. |
| **Label lag** | The delay between a prediction and the label that shows whether it was right. Until it arrives, only proxies can be monitored. |

## Module 4 · Scalability

| | |
|---|---|
| **Axis of scale** | One direction an ML workflow grows in: more runs, more data, more users, more change. Each stops scaling at its own bottleneck. |
| **Sweep** | Many runs launched together over a space of configurations. |
| **Hyperparameter optimisation (HPO)** | A sweep in which each new configuration is chosen from the results of the runs before it. |
| **Holdout set** | A fixed set of labelled data that is never trained on and never changes, so model versions trained on different data versions can be compared on the same yardstick. |

## Added by the room

<div class="lines" style="height: 60mm"></div>

<p class="small">Printed double-sided for the morning of Day 1. Reprinted for Day 2 with the room's Day 1 additions typed in.</p>
