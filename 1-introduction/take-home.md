# Your workflow on the ring

Module 1 · optional take-home exercise · about 30 minutes. **This sheet is for you only.** You don't hand it in or show it to anyone. It is the one exercise in the workshop where you use your own setup.

<div class="ring-row" markdown="1">

<img src="../instructor/handout-src/lifecycle-ring.svg" alt="The lifecycle ring">

<div markdown="1">

**1. Map your workflow.** Think of one ML model your team builds or runs (or would like to). For each stage of the ring, write down what happens there today, what it produces (the **artifact**) and what you record about how it was made (the **metadata**). "Nothing", "by hand" and "only in Anna's head" are useful answers.

**2. Mark the gaps on the ring.** Circle the stages where nothing is recorded, put an **M** on stages done by hand, and draw a line where work passes from one person or team to another.

</div>
</div>

<table class="grid">
<thead><tr><th>Stage</th><th>What happens here today</th><th>Artifact it produces</th><th>What is recorded about it</th></tr></thead>
<tbody>
<tr><td>Data</td><td></td><td></td><td></td></tr>
<tr><td>Experiment</td><td></td><td></td><td></td></tr>
<tr><td>Train</td><td></td><td></td><td></td></tr>
<tr><td>Evaluate</td><td></td><td></td><td></td></tr>
<tr><td>Package</td><td></td><td></td><td></td></tr>
<tr><td>Deploy</td><td></td><td></td><td></td></tr>
<tr><td>Monitor</td><td></td><td></td><td></td></tr>
<tr><td>Feedback</td><td></td><td></td><td></td></tr>
</tbody>
</table>

**3. Your top three failure modes.** What is most likely to go wrong in this workflow, or has already gone wrong? Use the cards overleaf for inspiration.

<table class="grid">
<thead><tr><th>#</th><th>What goes wrong</th><th>Stage</th><th>Capability that would prevent it</th></tr></thead>
<tbody>
<tr><td>1</td><td></td><td></td><td></td></tr>
<tr><td>2</td><td></td><td></td><td></td></tr>
<tr><td>3</td><td></td><td></td><td></td></tr>
</tbody>
</table>

**4. Your definition, after today.** Rewrite this morning's post-it definition of MLOps in one sentence. Keep it: we come back to the definitions at the end of the workshop.

<div class="lines" style="height: 16mm"></div>

<div style="page-break-before: always"></div>

## Inspiration: the failure-mode cards

All eleven cards from the failure-mode game, written around the satellite-image triage model. The game dealt three of them; the rest are here. For each, ask: could this happen to us, at which stage, and what would we notice?

| | |
|---|---|
| **Which model was that?** | In March the model hit 91%. Today nobody can rebuild it: the training subset, the seed and the learning rate were never written down. |
| **Works on my laptop** | A colleague reruns your training script on the same data and gets 74% instead of 89%. Their machine has a newer torchvision with different default image transforms. |
| **Too good to be true** | Evaluation reports 97%. Later it turns out that neighbouring tiles from the same scene ended up in both the training split and the test split. |
| **New sensor, same model** | The imagery provider recalibrates its sensor, and tiles arrive slightly brighter. For six weeks the model labels far more tiles "Industrial", and nobody notices. |
| **Winter is coming** | In December, snow-covered fields are classified as "Pasture" instead of "AnnualCrop". Accuracy drops, but the team only finds out at the quarterly review. |
| **Trusted too much** | Analysts stop correcting the model's "River" predictions because it is usually right. The uncorrected labels feed the next retraining, and the errors grow. |
| **The backlog** | A collection of 2 million new tiles arrives at once. Inference on the single CPU server will take nine days, but the analysts need results this week. |
| **One experiment a day** | Training on the full dataset takes all night, so the team can try only one idea per day, and it stops exploring. |
| **Which version is live?** | Three analyst teams each run their own copy of the model. When someone reports a wrong label, nobody can say which model version produced it. |
| **Copied by hand** | Deploying means copying model.pt to the server by hand. One Friday the wrong file is copied, and an untested model serves predictions all weekend. |
| **Renamed folder** | The data team renames the folder "HerbaceousVegetation" to "Herbaceous". The training pipeline silently drops the class and trains a 9-class model. |

**Capabilities to choose from:** data versioning · data validation · experiment tracking · pinned environment (containers) · model registry · automated build & deploy (CI/CD) · input drift monitoring · performance monitoring · feedback & relabelling process · scalable compute. Add your own if none fits.

<p class="small">Card texts: <code>instructor/failure-mode-game/public/js/content.js</code>. Vocabulary: <code>handouts/vocabulary.pdf</code>.</p>
