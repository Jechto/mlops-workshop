// GET /api/state?t=<table>: the current view, polled by every screen.
import { publicView } from '../public/js/game.js';
import { load } from '../lib/store.js';
import { guarded, json } from '../lib/http.js';

export function GET(request) {
  return guarded(async () => {
    const t = Number(new URL(request.url).searchParams.get('t')) || null;
    const { game, tables } = await load();
    return json(publicView(game, tables, t));
  });
}
