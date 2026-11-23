# Failure-mode game

A classroom game for teaching the ML lifecycle. Tables get the same few failure
scenarios, place each one on the lifecycle ring, and pick the capability that would
have prevented it. Answers stay hidden until every table has locked in. Then the
projector reveals where the room disagrees, the most contested card goes to a
re-vote, and the debrief shows which module covers each card.

- `/`: press **Join** to get the next free table number (one laptop per table). A
  laptop that already joined can open its table again from here.
- `/table?t=3`: the table screen
- `/projector`: the shared screen. Enter the facilitator key (bottom right) to get
  the controls: Next/Back phase, skip tables that are stuck, and start a new game with
  other cards, either keeping the tables that have joined or starting with none. You
  can also open `/projector#key=<key>`.

There is no fixed number of tables: a table takes part once a laptop has joined as it,
and numbers nobody claimed never show up. The cap is 30 tables.

Content (stages, capabilities, modules, cards) lives in `public/js/content.js`. The
game rules live in `public/js/game.js` and are shared by the browser and the API.

## Run locally

Requires Node.js 20+. No dependencies to install.

```bash
npm run dev     # http://localhost:3000, facilitator key "dev", state kept in memory
npm test        # game rules, API, and the Upstash protocol
```

Set `PORT`, `FACILITATOR_KEY`, or the Upstash variables below to override the defaults.

## Deploy (Vercel)

Plain static files in `public/` plus three functions in `api/`. There is no build step.

| Env var | Purpose |
|---|---|
| `FACILITATOR_KEY` | Unlocks the projector controls. Required on Vercel. |
| `KV_REST_API_URL` + `KV_REST_API_TOKEN`, or `UPSTASH_REDIS_REST_URL` + `UPSTASH_REDIS_REST_TOKEN` | Upstash Redis REST connection, injected by the Vercel Marketplace integration |

State is one Redis key for the game, one per table, and a counter that hands out table numbers, kept for 7 days. Every screen
polls `/api/state` every 2 seconds (every 10 seconds while the tab is hidden), and each
poll costs one Redis command.

One game runs at a time per deployment.
