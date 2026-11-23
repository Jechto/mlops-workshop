// POST /api/facilitator {action, ...} with header x-facilitator-key: phase changes and
// new games. `action: "check"` only verifies the key.
import { createHash, timingSafeEqual } from 'node:crypto';
import { facilitatorAction, newTable, publicView } from '../public/js/game.js';
import { load, saveGame, saveTable } from '../lib/store.js';
import { guarded, json, readBody } from '../lib/http.js';

// Locally the key defaults to "dev"; on Vercel it must be set.
const KEY = process.env.FACILITATOR_KEY || (process.env.VERCEL ? '' : 'dev');
const digest = s => createHash('sha256').update(String(s)).digest();
const keyOk = given => !!KEY && timingSafeEqual(digest(given), digest(KEY));

export function POST(request) {
  return guarded(async () => {
    if (!KEY) return json({ error: 'FACILITATOR_KEY is not set on the server.' }, 500);
    if (!keyOk(request.headers.get('x-facilitator-key') || '')) return json({ error: 'Wrong facilitator key.' }, 401);
    const a = await readBody(request);
    const { game, tables } = await load();
    if (a.action === 'check') return json(publicView(game, tables));
    const res = facilitatorAction(game, tables, a);
    if (res.error) return json({ error: res.error, ...publicView(game, tables) }, 409);
    await saveGame(res.game, { resetTables: res.resetTables });
    for (const t of res.keepTables || []) await saveTable(t, { ...newTable(res.game.id), joined: true });
    const next = res.resetTables ? (await load()) : { game: res.game, tables };
    return json(publicView(next.game, next.tables));
  });
}
