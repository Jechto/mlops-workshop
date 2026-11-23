# Module 1: Introduction to MLOps (instructor notes)

Module 1 (Day 1, 09:00–12:00) uses no participant VPS. Its in-room exercises are a group discussion and the failure-mode game; its optional take-home exercise is a private worksheet. Slides: [`slides/01-introduction.md`](../slides/01-introduction.md).

| File | What it is | Who uses it |
|---|---|---|
| [`discussion-card.pdf`](../../1-introduction/discussion-card.pdf) | The printed card, the same for every table: the prompts slide on the front, the "In your group" slide on the back (A4 landscape) | Print double-sided, one sheet per table |
| [`discussion-prompts.md`](../../1-introduction/discussion-prompts.md) / `.pdf` | The same prompts and instructions as text, for the repo | Participants, if they want it |
| [`take-home.md`](../../1-introduction/take-home.md) / `.pdf` | Optional take-home: map your own workflow onto the ring, find the gaps, pick your top three failure modes | Participants, privately |
| [`1-room-record.md`](1-room-record.md) | Template for typing in the post-it clusters, the rewritten definitions, the game result and the room's new terms | Co-teacher on the day; read again in Module 4's wrap-up |
| [`failure-mode-cards.md`](../../1-introduction/failure-mode-cards.md) / `.pdf` | The failure-mode game on paper: how to play, the numbered ring and capabilities A–J on the front, the six cards with answer boxes on the back | Print double-sided, one sheet per table |
| [`../handout-src/vocabulary.md`](../handout-src/vocabulary.md) / `.pdf` | The vocabulary sheet: Module 1's terms on the front, Modules 2–4's terms and the room's additions on the back | Every participant, printed double-sided; reprinted for Day 2 |
| [`../handout-src/lifecycle-ring-numbered.svg`](../handout-src/lifecycle-ring-numbered.svg) | The lifecycle ring with stages numbered 1–8, as on the game sheet (`lifecycle-ring.svg` is the plain version) | Print on A3 for the board |

Rebuild the PDFs after editing:

```bash
uv run instructor/handout-src/build_overview.py instructor/handout-src/vocabulary.md 1-introduction/discussion-prompts.md 1-introduction/failure-mode-cards.md 1-introduction/take-home.md
```

The discussion card is cut from the deck: the slides "Six prompts" and "In your group" (pages 24–25 today; check the numbers if slides were added before them). Export the deck, then:

```bash
pdfjam --paper a4paper --landscape handouts/01-introduction.pdf 24,25 -o 1-introduction/discussion-card.pdf
```

## Before the day

- [ ] Print: one discussion card per table (`discussion-card.pdf`, double-sided; for landscape pages pick "flip on short edge"), one A3 sheet per table, one failure-mode sheet per table (`failure-mode-cards.pdf`, double-sided), the lifecycle ring on A3 for the board (it holds the game's post-its too, so leave room around it), the vocabulary sheet for everyone (and spare worksheets for those who want paper).
- [ ] Bring: post-its (one pad per table), markers, tape or blu-tack, a phone to photograph the board.

## Run sheet

| Time | Block | Nicki | Co-teacher |
|---|---|---|---|
| 09:00–09:40 | Lecture 1 | Lecture; show of hands on Knight Capital (ML or software failure?) before revealing; "Classic ML, deep learning, LLMs" slide before the working definition | Note terms people use that are not on the vocabulary sheet |
| 09:40–09:45 | Post-its, alone | State the one rule first, then 5 min of silent writing; everyone sticks their post-it on the board, unsorted | Hand out post-its and markers |
| 09:45–10:10 | Group prompts | Hand out the cards (same card for every table; groups pick their own prompts). Cluster the post-its on the board and name the clusters; call "5 minutes: rewrite the definition" at 10:05 | Walk between tables; photograph the board once it is clustered |
| 10:10–10:20 | Plenary | Summarise the clusters (about 3 min), then each group shares a finding and reads its definition; reveal the full Kreuzberger definition and what ours left out | Photograph the A3 sheets; start typing sections 1–2 of `room-record.md` |
| 10:20–10:35 | Break | Write cluster names on post-its for the ring on the board | Finish typing sections 1–2 of `room-record.md` |
| 10:35–11:10 | Lecture 2 | Start by placing the clusters on the printed ring | Record where the clusters landed |
| 11:10–11:15 | Game setup | Explain the rules; the sheets go out | Hand out a sheet and a few post-its per table |
| 11:15–11:33 | Placing | Six cards, about 3 minutes each; call the time at halfway and with 3 minutes left. Tables write their answers and one post-it per card, kept hidden | Walk between tables |
| 11:33–11:47 | Debrief | Reveal: all post-its on the board at once → the most spread-out card first → show-of-hands re-vote → our take per card (one slide each). **Do not cut this.** | Photograph the board before anything moves; note the contested card and how many hands moved |
| 11:47–11:50 | Module reveal | Which module covers each card; the slide "the rest of the workshop, on the ring" | |
| 11:50–12:00 | Wrap-up | One term per table from memory; "did the clusters move?"; vocabulary sheet; take-home | Record new terms |


## After the day

- Type the room's new terms into "Added by the room" in `instructor/handout-src/vocabulary.md`, rebuild the PDF and print it for the morning of Day 2.
- Commit `room-record.md`. The Module 4 wrap-up reads it.
