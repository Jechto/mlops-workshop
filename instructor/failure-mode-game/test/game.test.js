import { test } from 'node:test';
import assert from 'node:assert/strict';
import { aggregate, facilitatorAction, mostContested, newGame, newTable, publicView, tableAction, waitingFor } from '../public/js/game.js';

// n joined tables followed by two slots nobody claimed
const setup = (n = 3) => {
  const game = newGame({ deal: ['1', '4', '7'] }, 'g');
  const tables = Array.from({ length: n + 2 }, (_, i) => ({ ...newTable('g'), joined: i < n }));
  return { game, tables };
};
const place = (game, table, answers) => {
  let t = table;
  for (const [cardId, stage, cap] of answers) {
    t = tableAction(game, t, { action: 'pick', card: cardId, field: 'stage', value: stage }).table;
    t = tableAction(game, t, { action: 'pick', card: cardId, field: 'cap', value: cap }).table;
  }
  return tableAction(game, t, { action: 'submit' });
};
const next = (game, tables, force = false) => facilitatorAction(game, tables, { action: 'next', force }).game;

test('picks are refused outside the place phase and for unknown values', () => {
  const { game, tables } = setup();
  assert.ok(tableAction(game, tables[0], { action: 'pick', card: '1', field: 'stage', value: 'Data' }).error);
  const g = { ...game, phase: 'place' };
  assert.ok(tableAction(g, tables[0], { action: 'pick', card: '1', field: 'stage', value: 'Nope' }).error);
  assert.ok(tableAction(g, tables[0], { action: 'pick', card: '2', field: 'stage', value: 'Data' }).error, 'card not dealt');
  assert.ok(tableAction(g, tables[0], { action: 'submit' }).error, 'cannot lock in before placing every card');
});

test('a locked-in table cannot change its answers', () => {
  const { game, tables } = setup();
  const g = { ...game, phase: 'place' };
  const { table } = place(g, tables[0], [['1', 'Data', 'Data validation'], ['4', 'Monitor', 'Input drift monitoring'], ['7', 'Deploy', 'Scalable compute']]);
  assert.equal(table.submitted, true);
  assert.ok(tableAction(g, table, { action: 'pick', card: '1', field: 'stage', value: 'Train' }).error);
});

test('the facilitator waits for every table unless forced', () => {
  const { game, tables } = setup();
  const g = next(game, tables);
  assert.equal(g.phase, 'place');
  assert.ok(facilitatorAction(g, tables, { action: 'next' }).error);
  assert.equal(next(g, tables, true).phase, 'reveal');
});

test('answers stay hidden until the reveal', () => {
  const { game, tables } = setup(2);
  const g = { ...game, phase: 'place' };
  tables[0] = place(g, tables[0], [['1', 'Data', 'Data validation'], ['4', 'Monitor', 'Input drift monitoring'], ['7', 'Deploy', 'Scalable compute']]).table;
  const v = publicView(g, tables, 2);
  assert.equal(v.agg, null);
  assert.equal(v.status[0].submitted, true);
  assert.equal(v.me.submitted, false, 'a table only sees its own record');
  assert.ok(!JSON.stringify(v).includes('Data validation'));
  assert.ok(publicView({ ...g, phase: 'reveal' }, tables).agg);
});

test('the most contested card goes to the re-vote, with the first round kept as "before"', () => {
  const { game, tables } = setup(3);
  let g = next(game, tables);
  const ans = [
    [['1', 'Experiment', 'Experiment tracking'], ['4', 'Monitor', 'Input drift monitoring'], ['7', 'Deploy', 'Scalable compute']],
    [['1', 'Train', 'Data versioning'], ['4', 'Monitor', 'Input drift monitoring'], ['7', 'Deploy', 'Scalable compute']],
    [['1', 'Data', 'Model registry'], ['4', 'Monitor', 'Performance monitoring'], ['7', 'Deploy', 'Scalable compute']],
  ];
  ans.forEach((a, i) => { tables[i] = place(g, tables[i], a).table; });
  g = next(g, tables);
  assert.equal(g.phase, 'reveal');
  const agg = aggregate(g, tables);
  assert.equal(agg['7'].contest, 0);
  assert.equal(mostContested(agg, g.deal), '1');
  g = next(g, tables);
  assert.equal(g.phase, 'revote');
  assert.equal(g.contestedId, '1');
  assert.equal(g.before.n, 3);
  for (let i = 0; i < 3; i++) {
    let t = tableAction(g, tables[i], { action: 'rpick', field: 'stage', value: 'Experiment' }).table;
    t = tableAction(g, t, { action: 'rpick', field: 'cap', value: 'Experiment tracking' }).table;
    tables[i] = tableAction(g, t, { action: 'rsubmit' }).table;
  }
  g = next(g, tables);
  const v = publicView(g, tables);
  assert.equal(v.after.n, 3);
  assert.equal(v.after.stageAgree, 1);
  assert.equal(v.before.stageAgree, 1 / 3);
});

test('a new game validates its cards and can keep the joined tables', () => {
  const { game, tables } = setup();
  assert.ok(facilitatorAction(game, tables, { action: 'reset', deal: [] }).error);
  assert.ok(facilitatorAction(game, tables, { action: 'reset', deal: ['99'] }).error);
  const res = facilitatorAction(game, tables, { action: 'reset', deal: ['2', '5'] });
  assert.deepEqual(res.game.deal, ['2', '5']);
  assert.notEqual(res.game.id, game.id);
  assert.equal(res.resetTables, true);
  assert.deepEqual(res.keepTables, []);
  assert.deepEqual(facilitatorAction(game, tables, { action: 'reset', keep: true }).keepTables, [1, 2, 3]);
});

test('tables nobody claimed never show up or hold the game up', () => {
  const { game, tables } = setup(2);
  tables[1].joined = false;                       // slots 1 and 3 joined, 2 never claimed
  tables[2].joined = true;
  const g = { ...game, phase: 'place' };
  assert.deepEqual(publicView(g, tables).status.map(s => s.t), [1, 3]);
  assert.equal(waitingFor(g, tables), 2);
  tables[0] = place(g, tables[0], [['1', 'Data', 'Data validation'], ['4', 'Monitor', 'Input drift monitoring'], ['7', 'Deploy', 'Scalable compute']]).table;
  tables[2] = place(g, tables[2], [['1', 'Train', 'Data validation'], ['4', 'Monitor', 'Input drift monitoring'], ['7', 'Deploy', 'Scalable compute']]).table;
  assert.equal(waitingFor(g, tables), 0);
  assert.equal(facilitatorAction(g, tables, { action: 'next' }).game.phase, 'reveal');
});
