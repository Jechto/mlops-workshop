# Designing monitoring: scenario cards

Module 3 · group exercise · 10:45–11:30. Each table picks **one** card and fills a [monitoring canvas](monitoring-canvas.md) for it. Try to spread out: at least two tables per card.

**The rule for every card:** the system runs inside a closed network. **Monitoring data cannot leave the enclave.** No SaaS dashboards, no vendor telemetry, no sending samples out for labelling.

---

## A · Aerial image triage

**What it does.** A model looks at frames from drone sorties and flags those with vehicles or new structures. Flagged frames go to an analyst queue; the rest are archived.

**Inputs and volume.** About 40,000 frames per sortie, 2–6 sorties a day, in bursts. Two drone types with different cameras. Frames arrive after the drone lands.

**Who uses it.** Six imagery analysts work the queue. They mark each flagged frame "confirmed" or "false alarm".

**When the truth arrives.** False alarms are known within a day, because analysts see every flagged frame. **Missed** vehicles in unflagged frames are only found when someone happens to look, sometimes never.

**What changes.** Seasons (snow, foliage), a third drone type arriving next year, new areas of operation, a camera firmware update.

**What a failure costs.** A flood of false alarms burns analyst hours and teaches them to ignore the queue. A miss is silent.

---

## B · Document routing

**What it does.** Incoming documents (reports, transcripts, scanned letters) are classified into 14 topics and routed to the team that owns the topic.

**Inputs and volume.** About 3,000 documents a day in Danish, English, and a growing share of other languages. Some are OCR'd scans with errors.

**Who uses it.** 14 analyst teams. A team that gets a document outside its topic forwards it by hand to the right team.

**When the truth arrives.** A forward is a correction, but only if the forwarding is recorded. Documents that are wrongly routed and nobody forwards stay wrong.

**What changes.** New topics are created when priorities change, two teams merge, a new source starts sending scanned documents, a language becomes common that was rare in training.

**What a failure costs.** A document sits in the wrong team's inbox for days. Teams lose trust and start reading everything.

<div style="page-break-before: always"></div>

## C · Network anomaly detection

**What it does.** A model scores network flows inside an internal network and raises the most unusual ones as alerts for a security analyst.

**Inputs and volume.** About 50 million flows a day, summarised into features (bytes, ports, durations, peers). Volume drops at night and at weekends.

**Who uses it.** A two-person security team on shift, with a daily budget of about 30 alerts they can investigate properly.

**When the truth arrives.** An investigated alert is labelled "benign" or "incident" within hours. Uninvestigated flows are never labelled. Real incidents are rare: a few a year.

**What changes.** New software rolled out to every machine, a new backup schedule, staff working from a new site, an attacker who behaves "normally" on purpose.

**What a failure costs.** Too many alerts and the team stops reading them. A missed incident can go unnoticed for months.

---

## D · Speech transcription

**What it does.** Recorded radio and phone audio is transcribed to searchable text in Danish and English. Analysts search the text and listen to the parts they find.

**Inputs and volume.** About 600 hours of audio a week from several recording systems, with different microphones, codecs and noise levels.

**Who uses it.** Around 40 analysts search the transcripts. A few of them correct transcripts when they listen, but only for the parts they need.

**When the truth arrives.** Corrected passages are a small, biased sample: only what someone searched for and listened to. A full manual transcript of a sample costs about 4 hours per hour of audio.

**What changes.** A new recording system with another codec, a new dialect or language mix, new names and terms (people, places, equipment) the model has never heard.

**What a failure costs.** A name that is always mis-transcribed can't be found by search, so nobody even knows it is there.
