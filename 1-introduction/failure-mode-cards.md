<!-- Printable sheet for the Module 1 failure-mode game: print double-sided, one sheet per table.
     Edit here, then rebuild the PDF: uv run instructor/handout-src/build_overview.py 1-introduction/failure-mode-cards.md -->

# Failure-mode game

Module 1 · one sheet per table · 18 minutes to place six cards

## How to play

1. **Read a card** on the back. Something went wrong with the satellite-image triage model.
2. **Agree on one stage** of the ring where it went wrong, and **one capability** (A–J) that would have prevented it. Argue: you only get one answer per card. Write both on the card, with one sentence on why.
3. **Write a post-it per card** with the card number and your capability letter, for example *1 · C*. Keep it at your table.
4. **Reveal:** when we call it, every table sticks its post-its on the ring on the board, on the stage it chose, at the same time.

There is no single right answer. What we are after is **where tables disagree**.

<div class="ringcaps" markdown="1">
<img src="../instructor/handout-src/lifecycle-ring-numbered.svg" alt="The lifecycle ring with its eight stages numbered" />
<div markdown="1">

## Capabilities

| | |
|---|---|
| **A** | Data versioning |
| **B** | Data validation |
| **C** | Experiment tracking |
| **D** | Pinned environment (containers) |
| **E** | Model registry |
| **F** | Automated build & deploy (CI/CD) |
| **G** | Input drift monitoring |
| **H** | Performance monitoring |
| **I** | Feedback & relabelling process |
| **J** | Scalable compute |

</div>
</div>

<style>
.ringcaps { display: grid; grid-template-columns: 88mm 1fr; gap: 6mm; align-items: center; margin-top: 6mm; }
.ringcaps img { width: 85mm; height: 85mm; }
.ringcaps td:first-child { width: 8mm; color: #990000; }
.card { border: 0.6pt solid #bbb; border-left: 2.5pt solid #990000; padding: 2mm 3.5mm; margin-bottom: 2.5mm; break-inside: avoid; }
.card h3 { margin: 0 0 1mm 0; font-size: 11.5pt; }
.card p { margin: 0 0 2mm 0; }
.answer { display: grid; grid-template-columns: 28mm 34mm 1fr; gap: 5mm; font-weight: 700; color: #990000; font-size: 9pt; margin-top: 1mm; }
.answer span { border-bottom: 0.6pt solid #999; padding-bottom: 9mm; }
.why { font-weight: 700; color: #990000; font-size: 9pt; margin-top: 2mm; border-bottom: 0.6pt solid #999; padding-bottom: 7mm; }
</style>

<div style="page-break-before: always"></div>

# The cards

Table: ______

<div class="card" markdown="1">

### Card 1 · Which model was that?

In March the model hit 91%. Today nobody can rebuild it: the training subset, the seed and the learning rate were never written down.

<div class="answer"><span>Stage (1–8):</span><span>Capability (A–J):</span><span>Why:</span></div>
</div>

<div class="card" markdown="1">

### Card 2 · New sensor, same model

The imagery provider recalibrates its sensor, and tiles arrive slightly brighter. For six weeks the model labels far more tiles "Industrial", and nobody notices.

<div class="answer"><span>Stage (1–8):</span><span>Capability (A–J):</span><span>Why:</span></div>
</div>

<div class="card" markdown="1">

### Card 3 · Trusted too much

Analysts stop correcting the model's "River" predictions because it is usually right. The uncorrected labels feed the next retraining, and the errors grow.

<div class="answer"><span>Stage (1–8):</span><span>Capability (A–J):</span><span>Why:</span></div>
</div>

<div class="card" markdown="1">

### Card 4 · The backlog

A collection of 2 million new tiles arrives at once. Inference on the single CPU server will take nine days, but the analysts need results this week.

<div class="answer"><span>Stage (1–8):</span><span>Capability (A–J):</span><span>Why:</span></div>
</div>

<div class="card" markdown="1">

### Card 5 · Copied by hand

Deploying means copying model.pt to the server by hand. One Friday the wrong file is copied, and an untested model serves predictions all weekend.

<div class="answer"><span>Stage (1–8):</span><span>Capability (A–J):</span><span>Why:</span></div>
</div>

<div class="card" markdown="1">

### Card 6 · Renamed folder

The data team renames the folder "HerbaceousVegetation" to "Herbaceous". The training pipeline silently drops the class and trains a 9-class model.

<div class="answer"><span>Stage (1–8):</span><span>Capability (A–J):</span><span>Why:</span></div>
</div>
