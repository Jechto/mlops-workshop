// Game rules: plain data in, plain data out, no DOM and no storage. Shared by the
// API functions (which enforce the rules) and the browser (which renders the view).
//
// State is one `game` record (owned by the facilitator) plus one `table` record per
// table slot (each written only by that table's laptop), so tables never overwrite each
// other. There is no fixed number of tables: a table takes part once it has joined, and
// slots nobody claimed never show up.

import { STAGES, CAPS, CARDS, DEFAULT_DEAL } from './content.js';

export const PHASES = ['lobby', 'place', 'reveal', 'revote', 'revoteReveal', 'debrief'];
export const PHASE_LABELS = {
  lobby: 'Lobby', place: 'Place (blind)', reveal: 'Reveal', revote: 'Re-vote', revoteReveal: 'Re-vote result', debrief: 'Debrief',
};
export const MAX_TABLES = 30;

export const card = id => CARDS.find(c => c.id === id);
export const complete = a => !!(a && a.stage && a.cap);
const atLeast = (game, phase) => PHASES.indexOf(game.phase) >= PHASES.indexOf(phase);

/** Table numbers (1-based) of the tables that have joined. `tables` holds every slot. */
export const joinedTables = tables => tables.flatMap((t, i) => (t.joined ? [i + 1] : []));

// The game that exists before the facilitator has started one. Deterministic, so every
// request agrees on it without anything being stored.
export const DEFAULT_GAME = Object.freeze({
  id: 'default', phase: 'lobby', deal: DEFAULT_DEAL, contestedId: null, before: null,
});

export function newGame({ deal = DEFAULT_DEAL } = {}, id = randomId()) {
  return { id, phase: 'lobby', deal: [...deal], contestedId: null, before: null };
}

export function newTable(gameId) {
  return { gameId, joined: false, answers: {}, submitted: false, revote: {}, revoteDone: false };
}

function randomId() {
  return Math.random().toString(36).slice(2, 10);
}

const fail = error => ({ error });

function validPick(field, value) {
  return (field === 'stage' && STAGES.includes(value)) || (field === 'cap' && CAPS.includes(value));
}

/** A table's action. Returns { table } (the new table record) or { error }. */
export function tableAction(game, table, a) {
  const t = structuredClone(table);
  switch (a.action) {
    case 'join':
      t.joined = true;
      return { table: t };
    case 'pick':
      if (game.phase !== 'place') return fail('Placing is closed.');
      if (t.submitted) return fail('Your table has already locked in.');
      if (!game.deal.includes(a.card)) return fail('That card is not in this game.');
      if (!validPick(a.field, a.value)) return fail('Unknown choice.');
      t.joined = true;
      t.answers[a.card] = { ...t.answers[a.card], [a.field]: a.value };
      return { table: t };
    case 'submit':
      if (game.phase !== 'place') return fail('Placing is closed.');
      if (!game.deal.every(id => complete(t.answers[id]))) return fail('Place every card first.');
      t.submitted = true;
      return { table: t };
    case 'rpick':
      if (game.phase !== 'revote') return fail('The re-vote is closed.');
      if (t.revoteDone) return fail('Your table has already voted.');
      if (!validPick(a.field, a.value)) return fail('Unknown choice.');
      t.joined = true;
      t.revote = { ...t.revote, [a.field]: a.value };
      return { table: t };
    case 'rsubmit':
      if (game.phase !== 'revote') return fail('The re-vote is closed.');
      if (!complete(t.revote)) return fail('Pick a stage and a capability first.');
      t.revoteDone = true;
      return { table: t };
  }
  return fail('Unknown action.');
}

/** How many joined tables the facilitator would have to skip to leave the current phase. */
export function waitingFor(game, tables) {
  const joined = tables.filter(t => t.joined);
  if (game.phase === 'place') return joined.filter(t => !t.submitted).length;
  if (game.phase === 'revote') return joined.filter(t => !t.revoteDone).length;
  return 0;
}

/**
 * A facilitator action. Returns { game, resetTables, keepTables } or { error }.
 * `tables` holds the current game's table records, one per slot. A new game with
 * `keep: true` carries the joined tables over (keepTables lists their numbers).
 */
export function facilitatorAction(game, tables, a) {
  const g = structuredClone(game);
  switch (a.action) {
    case 'reset': {
      const deal = Array.isArray(a.deal) ? a.deal : g.deal;
      if (!deal.length || !deal.every(id => card(id)) || new Set(deal).size !== deal.length) return fail('Pick at least one card.');
      return { game: newGame({ deal }), resetTables: true, keepTables: a.keep ? joinedTables(tables) : [] };
    }
    case 'next': {
      const i = PHASES.indexOf(g.phase);
      if (i === PHASES.length - 1) return fail('The game is over. Start a new one.');
      if (waitingFor(g, tables) && !a.force) return fail('Still waiting for tables.');
      g.phase = PHASES[i + 1];
      if (g.phase === 'revote') {
        const agg = aggregate(g, tables);
        g.contestedId = mostContested(agg, g.deal);
        g.before = agg[g.contestedId];
      }
      return { game: g };
    }
    case 'back': {
      const i = PHASES.indexOf(g.phase);
      if (i === 0) return fail('Already in the lobby.');
      g.phase = PHASES[i - 1];
      return { game: g };
    }
  }
  return fail('Unknown action.');
}

/**
 * Counts per card: n answers, counts by stage and capability, agreement shares, and
 * `contest` (0 = everyone agrees on both, higher = more disagreement, -1 = fewer than 2 answers).
 * The first round counts locked-in tables; the re-vote round counts submitted re-votes.
 */
export function aggregate(game, tables, revote = false) {
  const out = {};
  for (const id of game.deal) out[id] = { n: 0, stage: {}, cap: {} };
  for (const t of tables) {
    const entries = revote
      ? (t.revoteDone && game.contestedId ? [[game.contestedId, t.revote]] : [])
      : (t.submitted ? game.deal.map(id => [id, t.answers[id]]) : []);
    for (const [id, a] of entries) {
      if (!complete(a) || !out[id]) continue;
      const o = out[id];
      o.n++;
      o.stage[a.stage] = (o.stage[a.stage] || 0) + 1;
      o.cap[a.cap] = (o.cap[a.cap] || 0) + 1;
    }
  }
  for (const o of Object.values(out)) {
    const top = m => Math.max(0, ...Object.values(m));
    o.stageAgree = o.n ? top(o.stage) / o.n : 0;
    o.capAgree = o.n ? top(o.cap) / o.n : 0;
    o.contest = o.n >= 2 ? 1 - (o.stageAgree + o.capAgree) / 2 : -1;
  }
  return out;
}

/** The card with the most disagreement; ties go to the card with more answers, then deal order. */
export function mostContested(agg, deal) {
  return [...deal].sort((a, b) => agg[b].contest - agg[a].contest || agg[b].n - agg[a].n)[0];
}

/** Dealt cards ordered by disagreement, most contested first. */
export function byDisagreement(agg, deal) {
  return [...deal].sort((a, b) => agg[b].contest - agg[a].contest);
}

/**
 * What a client may see. Answers stay hidden until the reveal: before it, only progress
 * counts leave the server, plus the asking table's own record.
 * `me` is a 1-based table number, or null for the projector.
 */
export function publicView(game, tables, me = null) {
  const view = {
    game: { id: game.id, phase: game.phase, deal: game.deal, contestedId: game.contestedId },
    // joined tables only, in table-number order
    status: joinedTables(tables).map(n => {
      const t = tables[n - 1];
      return { t: n, placed: game.deal.filter(id => complete(t.answers[id])).length, submitted: t.submitted, revoteDone: t.revoteDone };
    }),
    me: me && tables[me - 1] ? tables[me - 1] : null,
    agg: null, before: null, after: null,
  };
  if (atLeast(game, 'reveal')) view.agg = aggregate(game, tables);
  if (atLeast(game, 'revote')) view.before = game.before;
  if (atLeast(game, 'revoteReveal')) view.after = aggregate(game, tables, true)[game.contestedId] || null;
  return view;
}
