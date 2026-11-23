# Instructor material

Everything the teachers need that participants don't. Participants see this folder too (it's in the same repo), so keep it free of anything they must not read.

| Path | Contents |
|---|---|
| `notes/` | Per module: the files, the project folders, reference values, the before-the-day checklist and the run sheet. `1-room-record.md` is the Module 1 template the co-teacher fills in on the day. |
| `slides/` | One [Slidev](https://sli.dev) deck per module, sharing the theme in `slides/style.css` |
| `handout-src/` | Sources for the printed sheets (day overview, vocabulary) and `build_overview.py`, which renders Markdown to PDF |
| `scripts/` | Participant VPS provisioning (`provision.sh`), the probe (`vps-check.sh`), and `build_inbox.py`; see [scripts/README.md](scripts/README.md) |
| `GLOSSARY.md` | The workshop's own vocabulary, for whoever edits the materials |

## Changing the running example

There are no tags or branches: every starting point is a complete copy of the project in its own folder, in this order:

```
2-reproducibility/1-ladder → 2-lineage → solution
  → 3-monitoring/start → solution-part1 → solution
  → 4-scalability/start → solution-part1 → solution
```

Each step adds one hands-on's solution, or one module's new material, to the folder before it. A fix to shared code (`pipeline/`, `triage/`, the `Makefile`) therefore has to go into **every later folder that has that file**. Check with `diff -r` between neighbours that only the intended differences remain, for example:

```bash
diff -r -x .venv -x data 3-monitoring/start 3-monitoring/solution-part1    # only triage/serve.py
```

`4-scalability/colleague-change.patch` is made against `4-scalability/start/triage/fit.py`. Re-make it if that file changes, and check it still applies with `cd 4-scalability/start && patch -p1 --dry-run < ../colleague-change.patch`.

The data lives in `~/mlops-data` (override with `MLOPS_DATA=`), so a local copy needs the inbox first:

```bash
cd 4-scalability/solution
uv run python ../../instructor/scripts/build_inbox.py ~/EuroSAT_RGB.zip ~/mlops-data/inbox
make land BATCH=1 && make land BATCH=2
```

## Slides

Requires Node.js 20+.

```bash
cd instructor/slides
npm install
npx playwright install chromium   # once, needed for PDF export
npx slidev 01-introduction.md     # present or edit one deck at http://localhost:3030
npm run export                    # export every deck to handouts/<deck>.pdf
```

Every deck picks up `slides/style.css` automatically. Put shared images in `slides/public/`.

The **lifecycle ring** is a shared component, `slides/components/LifecycleRing.vue`, available in every deck: `<LifecycleRing half="dev" />`, `<LifecycleRing :highlight="['Monitor', 'Feedback']" />`, `<LifecycleRing active="Train" />`, `<LifecycleRing wall />` (see the comment at the top of the file). A static copy for print is `handout-src/lifecycle-ring.svg`.

## Handouts

```bash
uv run instructor/handout-src/build_overview.py                                       # day overview -> handouts/overview.pdf
uv run instructor/handout-src/build_overview.py instructor/handout-src/vocabulary.md  # -> handouts/vocabulary.pdf
uv run instructor/handout-src/build_overview.py 3-monitoring/scenario-cards.md        # any other sheet: the PDF goes next to the .md
```

To print, combine the sheets into two jobs in `instructor/print/`: `group_print.pdf` (one per table: discussion card, failure-mode sheet, Module 3 scenario cards) and `participant_print.pdf` (one per person: day overview, vocabulary sheet, MLOps canvas). Print both double-sided, A4, flip on long edge. The Module 3 monitoring canvas is A3 and is printed separately.

```bash
bash instructor/handout-src/build_print.sh
```
