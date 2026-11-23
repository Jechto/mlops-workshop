// Drives the API functions directly, backed by the in-memory store.
import { test } from 'node:test';
import assert from 'node:assert/strict';

delete process.env.KV_REST_API_URL; delete process.env.UPSTASH_REDIS_REST_URL; delete process.env.VERCEL;
process.env.FACILITATOR_KEY = 'secret';
const { GET } = await import('../api/state.js');
const { POST: table } = await import('../api/table.js');
const { POST: facilitator } = await import('../api/facilitator.js');

const post = (fn, body, headers = {}) => fn(new Request('http://x/api', {
  method: 'POST', headers: { 'content-type': 'application/json', ...headers }, body: JSON.stringify(body),
}));
const fac = body => post(facilitator, body, { 'x-facilitator-key': 'secret' });
const state = async t => (await GET(new Request(`http://x/api/state${t ? `?t=${t}` : ''}`))).json();

test('facilitator controls need the key', async () => {
  assert.equal((await post(facilitator, { action: 'next' })).status, 401);
  assert.equal((await post(facilitator, { action: 'next' }, { 'x-facilitator-key': 'wrong' })).status, 401);
  assert.equal((await fac({ action: 'check' })).status, 200);
});

const claim = async () => (await (await post(table, { action: 'claim' })).json()).t;

test('a full game through the API', async () => {
  assert.equal((await fac({ action: 'reset', deal: ['1', '4'] })).status, 200);
  assert.equal(await claim(), 1);
  assert.equal((await post(table, { t: 3, action: 'join' })).status, 200, 'a laptop can open a table number directly');
  assert.equal(await claim(), 2);
  assert.equal(await claim(), 4, 'claiming skips the number taken directly');
  assert.equal((await post(table, { t: 31, action: 'join' })).status, 400);
  assert.deepEqual((await state()).status.map(s => s.t), [1, 2, 3, 4]);

  // keep two of them: start over with tables 1 and 2 only
  await fac({ action: 'reset', deal: ['1', '4'] });
  assert.deepEqual((await state()).status, [], 'a new game without "keep" starts with no tables');
  for (const t of [1, 2]) await post(table, { t, action: 'join' });

  await fac({ action: 'next' });
  for (const t of [1, 2]) {
    for (const id of ['1', '4']) {
      await post(table, { t, action: 'pick', card: id, field: 'stage', value: t === 1 ? 'Data' : 'Train' });
      await post(table, { t, action: 'pick', card: id, field: 'cap', value: 'Data validation' });
    }
  }
  assert.equal((await post(table, { t: 1, action: 'submit' })).status, 200);
  assert.equal((await fac({ action: 'next' })).status, 409, 'table 2 has not locked in');
  assert.equal((await state(2)).agg, null);
  await post(table, { t: 2, action: 'submit' });
  const reveal = await (await fac({ action: 'next' })).json();
  assert.equal(reveal.game.phase, 'reveal');
  assert.equal(reveal.agg['1'].n, 2);

  const revote = await (await fac({ action: 'next' })).json();
  assert.equal(revote.game.contestedId, '1');
  await post(table, { t: 1, action: 'rpick', field: 'stage', value: 'Train' });
  await post(table, { t: 1, action: 'rpick', field: 'cap', value: 'Data validation' });
  await post(table, { t: 1, action: 'rsubmit' });
  const result = await (await fac({ action: 'next', force: true })).json();
  assert.equal(result.game.phase, 'revoteReveal');
  assert.equal(result.after.n, 1);
  assert.equal((await (await fac({ action: 'next' })).json()).game.phase, 'debrief');

  // a new game that keeps the tables: same numbers, fresh answers, new claims continue after them
  await fac({ action: 'reset', keep: true, deal: ['1', '4', '7'] });
  const kept = await state(1);
  assert.equal(kept.game.phase, 'lobby');
  assert.deepEqual(kept.status.map(s => s.t), [1, 2]);
  assert.equal(kept.me.submitted, false);
  assert.equal(await claim(), 3);
});
