# Module 1: Introduction to MLOps (instructor notes)

Module 1 (Day 1, 09:00–12:00) uses no participant VPS. Its in-room exercises are a group discussion and the failure-mode game; its optional take-home exercise is a private worksheet. Slides: [`slides/01-introduction.md`](../slides/01-introduction.md).

| File | What it is | Who uses it |
|---|---|---|
| [`discussion-prompts.md`](../../1-introduction/discussion-prompts.md) / `.pdf` | One printable card per table: the rule, the table's two prompts, the steps, the working definition | Print one per table |
| [`take-home.md`](../../1-introduction/take-home.md) / `.pdf` | Optional take-home: map your own workflow onto the ring, find the gaps, pick your top three failure modes | Participants, privately |
| [`1-room-record.md`](1-room-record.md) | Template for typing in the post-it clusters, the rewritten definitions, the game result and the room's new terms | Co-teacher on the day; read again in Module 4's wrap-up |
| [`instructor/failure-mode-game/`](../failure-mode-game/) | The failure-mode game web app, live at https://failure-mode.skaftenicki.dev | One laptop per table + the projector |
| [`../handout-src/vocabulary.md`](../handout-src/vocabulary.md) / `.pdf` | The vocabulary sheet: Module 1's terms on the front, Modules 2–4's terms and the room's additions on the back | Every participant, printed double-sided; reprinted for Day 2 |
| [`../handout-src/lifecycle-ring.svg`](../handout-src/lifecycle-ring.svg) | The lifecycle ring as a standalone image | Print on A3 for the board |

Rebuild the PDFs after editing:

```bash
uv run instructor/handout-src/build_overview.py instructor/handout-src/vocabulary.md 1-introduction/discussion-prompts.md 1-introduction/take-home.md
```

## Before the day

- [ ] Print: one discussion card per table, one A3 sheet per table, the lifecycle ring on A3 for the board, the vocabulary sheet for everyone (and spare worksheets for those who want paper).
- [ ] Bring: post-its (one pad per table), markers, tape or blu-tack, a phone to photograph the board.
- [ ] Morning of 25 Nov: check the Vercel Usage dashboard, then open `https://failure-mode.skaftenicki.dev/projector`, enter the facilitator key and start **New game…** with "keep current tables" unticked (cards 1, 4 and 7 are the default deal).
- [ ] Check the backup slides at the end of the deck (paper version of the game) in case the site or the room network is down.

## Run sheet

| Time | Block | Nicki | Co-teacher |
|---|---|---|---|
| 09:00–09:40 | Lecture 1 | Lecture; show of hands on Knight Capital (ML or software failure?) before revealing | Note terms people use that are not on the vocabulary sheet |
| 09:40–09:45 | Post-its, alone | State the one rule first, then 5 min of silent writing | Hand out post-its and markers |
| 09:45–09:55 | Clustering | 3 min silent clustering, then the room names the clusters | Photograph the board; start typing it into `room-record.md` |
| 09:55–10:15 | Table prompts | Hand out the table cards; walk between tables; call "6 minutes: rewrite the definition" at 10:09 | Walk between tables |
| 10:15–10:20 | Plenary | Clusters, then each table reads its definition; reveal the full Kreuzberger definition and what ours left out | Photograph the A3 sheets |
| 10:20–10:35 | Break | Write cluster names on post-its for the ring on the board | Finish typing sections 1–2 of `room-record.md` |
| 10:35–11:10 | Lecture 2 | Start by placing the clusters on the printed ring | Record where the clusters landed |
| 11:10–11:15 | Game setup | Tables open the site and press **Join** | Help tables join |
| 11:15–11:30 | Placing (blind) | Advance to Place; keep time | Help stuck tables |
| 11:30–11:45 | Debrief | Reveal → re-vote on the most contested card → our take per card. **Do not cut this.** | Note the contested card and the re-vote result |
| 11:45–11:50 | Module reveal | Which module covers each card; the slide "the rest of the workshop, on the ring" | |
| 11:50–12:00 | Wrap-up | One term per table from memory; "did the clusters move?"; vocabulary sheet; take-home | Record new terms |

**Fewer than six tables:** drop rows from the bottom of the prompt table (each prompt still appears at least once with four tables). **More than six:** start again from table 1's prompts.

## After the day

- Type the room's new terms into "Added by the room" in `instructor/handout-src/vocabulary.md`, rebuild the PDF and print it for the morning of Day 2.
- Commit `room-record.md`. The Module 4 wrap-up reads it.
