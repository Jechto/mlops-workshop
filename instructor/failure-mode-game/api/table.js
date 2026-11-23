// POST /api/table {t, action, card?, field?, value?}: a table joins, places a card,
// locks in, or votes. A table only ever writes its own record.
// POST /api/table {action: "claim"}: a new laptop gets the next free table number.
import { MAX_TABLES, publicView, tableAction } from '../public/js/game.js';
import { load, nextTableNumber, saveTable } from '../lib/store.js';
import { guarded, json, readBody } from '../lib/http.js';

export function POST(request) {
  return guarded(async () => {
    const a = await readBody(request);
    const { game, tables } = await load();
    if (a.action === 'claim') return claim(game, tables);
    const t = Number(a.t);
    if (!Number.isInteger(t) || t < 1 || t > MAX_TABLES) return json({ error: `Tables are numbered 1 to ${MAX_TABLES}.` }, 400);
    const res = tableAction(game, tables[t - 1], a);
    if (res.error) return json({ error: res.error, ...publicView(game, tables, t) }, 409);
    tables[t - 1] = res.table;
    await saveTable(t, res.table);
    return json(publicView(game, tables, t));
  });
}

// Numbers come from a counter; skip any slot a laptop already took by opening /table?t=N.
async function claim(game, tables) {
  for (;;) {
    const t = await nextTableNumber(game.id);
    if (t > MAX_TABLES) return json({ error: `The game is full (${MAX_TABLES} tables).` }, 409);
    if (tables[t - 1].joined) continue;
    tables[t - 1] = tableAction(game, tables[t - 1], { action: 'join' }).table;
    await saveTable(t, tables[t - 1]);
    return json({ t, ...publicView(game, tables, t) });
  }
}
