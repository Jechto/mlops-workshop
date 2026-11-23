# Monitoring canvas

**Scenario:** ______ &nbsp;&nbsp; **Table:** ______

Fill one row per monitoring layer. Be concrete. "Drift" is not a signal, but "mean audio level per hour vs. the training recordings" is.

<table class="canvas">
<thead>
<tr><th>Layer</th><th>Signal<br><span>what you measure</span></th><th>Reference<br><span>compared with what?</span></th><th>Threshold<br><span>when is it an alarm?</span></th><th>Who is alerted<br><span>and how fast?</span></th><th>Action<br><span>first rung on the ladder</span></th></tr>
</thead>
<tbody>
<tr><td><b>Outcome</b><br><span>is the mission better off?</span></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><b>Model</b><br><span>are the predictions right?</span></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><b>Data</b><br><span>do the inputs look like training data?</span></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><b>Service</b><br><span>does the API answer?</span></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><b>System</b><br><span>is the machine healthy?</span></td><td></td><td></td><td></td><td></td><td></td></tr>
</tbody>
</table>

<div class="boxes">
<div><b>Label lag.</b> What can't you see, and for how long? Which proxy covers that gap?</div>
<div><b>Inside the enclave.</b> Where does the monitoring data live, how long do you keep it, and who may look at it?</div>
</div>

**Action ladder:** ignore → investigate → roll back → relabel → retrain → redesign

<style>
@page { size: A3 landscape; margin: 14mm; }
body { font-size: 11pt; }
.canvas { width: 100%; border-collapse: collapse; margin: 6mm 0; }
.canvas thead { display: table-header-group; }
.canvas th, .canvas td { border: 1px solid #999; padding: 3mm; vertical-align: top; text-align: left; }
.canvas th { background: #f3efea; width: 17%; }
.canvas th:first-child, .canvas td:first-child { width: 13%; }
.canvas td { height: 25mm; }
.canvas span { font-weight: normal; font-size: 8.5pt; color: #6b6b70; }
.boxes { display: flex; gap: 6mm; margin-bottom: 4mm; }
.boxes div { flex: 1; border: 1px solid #999; padding: 3mm; height: 26mm; }
</style>
