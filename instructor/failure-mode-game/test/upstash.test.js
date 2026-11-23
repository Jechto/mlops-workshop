// The Upstash backend, against a fake REST endpoint that speaks the same protocol:
// POST <url> with a JSON command array and a bearer token, reply {result}.
import { test } from 'node:test';
import assert from 'node:assert/strict';

delete process.env.KV_REST_API_URL; delete process.env.KV_REST_API_TOKEN;
process.env.UPSTASH_REDIS_REST_URL = 'https://fake.upstash.io';
process.env.UPSTASH_REDIS_REST_TOKEN = 'tok';
process.env.VERCEL = '1';

const data = new Map();
const seen = [];
globalThis.fetch = async (url, init) => {
  assert.equal(url, 'https://fake.upstash.io');
  assert.equal(init.headers.Authorization, 'Bearer tok');
  const [cmd, ...args] = JSON.parse(init.body);
  seen.push(cmd);
  const result = cmd === 'MGET' ? args.map(k => data.get(k) ?? null)
    : cmd === 'SET' ? (data.set(args[0], args[1]), 'OK')
    : cmd === 'DEL' ? (args.forEach(k => data.delete(k)), args.length)
    : cmd === 'INCR' ? (data.set(args[0], String(Number(data.get(args[0]) || 0) + 1)), Number(data.get(args[0])))
    : cmd === 'EXPIRE' ? 1 : null;
  return new Response(JSON.stringify({ result }));
};

const { load, saveGame, saveTable, nextTableNumber, backendName } = await import('../lib/store.js');
const { newGame, newTable } = await import('../public/js/game.js');

test('reads and writes through the Upstash REST API', async () => {
  assert.equal(backendName(), 'upstash');
  const empty = await load();
  assert.equal(empty.game.id, 'default');
  assert.equal(empty.tables.length, 30);

  const game = newGame({ deal: ['1'] }, 'g1');
  await saveGame(game, { resetTables: true });
  await saveTable(1, { ...newTable('g1'), joined: true });
  await saveTable(2, { ...newTable('old'), joined: true });   // left over from an earlier game
  const { game: g, tables } = await load();
  assert.equal(g.id, 'g1');
  assert.deepEqual(tables.slice(0, 3).map(t => t.joined), [true, false, false]);
  assert.equal(await nextTableNumber('g1'), 1);
  assert.equal(await nextTableNumber('g1'), 2);
  assert.deepEqual([...new Set(seen)].sort(), ['DEL', 'EXPIRE', 'INCR', 'MGET', 'SET']);
});
