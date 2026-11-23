// The projector screen. With the facilitator key it also shows the controls: phases,
// skipping tables that are stuck, and starting a new game.

import { CARDS, MODULES, TITLE } from './content.js';
import { PHASES, PHASE_LABELS, byDisagreement, card } from './game.js';
import { bars, connect, esc, pct, ring } from './ui.js';

const proj = document.getElementById('proj');
const fac = document.getElementById('fac');
const keyform = document.getElementById('keyform');
const notice = document.getElementById('notice');
const KEY_STORE = 'failure-mode-game:key';

let view = null;
let key = localStorage.getItem(KEY_STORE);
let sel = null;            // card selected in the reveal list
let setupOpen = false;     // "New game" panel

// A key can also arrive as projector#key=...; the fragment never reaches the server.
const fromHash = new URLSearchParams(location.hash.slice(1)).get('key');
if (fromHash) { key = fromHash; localStorage.setItem(KEY_STORE, key); history.replaceState(null, '', location.pathname); }

const say = msg => { notice.textContent = msg || ''; };
const flash = msg => { say(msg); setTimeout(() => say(''), 4000); };
const conn = connect({ onView: v => { view = v; render(); }, onError: say });

async function control(body) {
  const err = await conn.send('facilitator', body, { 'x-facilitator-key': key });
  if (err === 'Wrong facilitator key.') { key = null; localStorage.removeItem(KEY_STORE); render(); }
  if (err) flash(err);
  return err;
}

const modtag = c => `<span class="modtag" style="background:${MODULES[c.mod].color}">${esc(MODULES[c.mod].tag)}</span>`;

/* ---------- projector screens ---------- */

function lobby(game, status) {
  return `<h1>${esc(TITLE)}</h1><p class="sub">One laptop per table. Open the address and press Join.</p>
    <div class="url">${esc(location.host)}</div>
    <p>Every table gets the same ${game.deal.length} cards. For each card, click where on the lifecycle it went wrong and pick the capability that would have prevented it.</p>
    <p class="caption" style="margin-top:1em">${status.length ? `${status.length} table${status.length === 1 ? '' : 's'} joined` : 'Waiting for the first table…'}</p>
    <div style="display:flex;flex-wrap:wrap;gap:.5em">${status.map(s => `<span class="chip on">Table ${s.t} ✓</span>`).join('')}</div>`;
}

function placing(game, status) {
  const done = status.filter(s => s.submitted).length;
  return `<h1>Place your cards</h1><p class="sub">Answers stay hidden until every table has locked in · ${done} of ${status.length} tables done</p>
    <div class="body"><div class="tiles">${status.map(s => `<div class="tile ${s.submitted ? 'done' : ''}"><b>Table ${s.t}</b>
      <div class="muted">${s.submitted ? 'Locked in ✓' : `placing… ${s.placed} of ${game.deal.length}`}</div></div>`).join('')}</div></div>`;
}

function reveal(game, agg) {
  const order = byDisagreement(agg, game.deal);
  const id = order.includes(sel) ? sel : order[0], o = agg[id], c = card(id);
  return `<h1>Where do we disagree?</h1><p class="sub">${order.length} cards, sorted by disagreement · the most contested card goes to a re-vote</p>
    <div class="body">
      <div class="cardlist">${order.map((x, i) => { const a = agg[x];
        return `<div class="cl-item ${x === id ? 'sel' : ''}" data-act="sel" data-v="${x}">${i === 0 ? '<span class="flag">⚑ </span>' : ''}<b>${esc(card(x).title)}</b>
          <span class="muted">· ${a.n} tables</span>
          <div class="agree ${a.stageAgree < 0.6 ? 'low' : ''}"><i style="width:${pct(a.stageAgree)}"></i></div>
          <span class="muted" style="font-size:.85em">stage ${pct(a.stageAgree)} · capability ${pct(a.capAgree)} agree</span></div>`; }).join('')}</div>
      <div class="ringbox">${ring({ size: 300, counts: o.stage })}</div>
      <div style="flex:1;min-width:0"><div class="card" style="font-size:.95em"><b>${esc(c.title)}</b><br>${esc(c.text)}</div>
        <p class="caption" style="margin-top:1em">Prevented by</p>${bars(o.cap, o.n)}</div>
    </div>`;
}

function revoting(game, status) {
  const c = card(game.contestedId), done = status.filter(s => s.revoteDone).length;
  return `<h1>Re-vote: ${esc(c.title)}</h1><p class="sub">The most contested card. Every table votes again · ${done} of ${status.length} in</p>
    <div class="body" style="flex-direction:column"><div class="card">${esc(c.text)}</div>
    <div class="tiles" style="margin-top:1em">${status.map(s => `<div class="tile ${s.revoteDone ? 'done' : ''}"><b>Table ${s.t}</b>
      <div class="muted">${s.revoteDone ? 'Voted ✓' : 'thinking…'}</div></div>`).join('')}</div></div>`;
}

function revoteResult(game, before, after) {
  const c = card(game.contestedId);
  const a = after || { n: 0, stage: {}, cap: {} };
  return `<h1>Did we move? ${esc(c.title)}</h1><p class="sub">Grey = first round (${before.n} tables) · red = re-vote (${a.n} tables)</p>
    <div class="body">
      <div style="flex:1"><p class="caption">Stage, before</p>${bars(before.stage, before.n, 'before')}
        <p class="caption" style="margin-top:1em">Stage, after</p>${bars(a.stage, a.n)}</div>
      <div style="flex:1"><p class="caption">Capability, before</p>${bars(before.cap, before.n, 'before')}
        <p class="caption" style="margin-top:1em">Capability, after</p>${bars(a.cap, a.n)}</div>
    </div>`;
}

function debrief(game) {
  const marks = {};
  game.deal.forEach(id => { const c = card(id); (marks[c.take.stage] ||= []).push({ tag: MODULES[c.mod].tag, color: MODULES[c.mod].color }); });
  const mods = Object.keys(MODULES).filter(m => CARDS.some(c => c.mod === m));
  return `<h1>Which module covers each card</h1><p class="sub">Our take on each card (one answer, not the only right one), coloured by the module that deals with it</p>
    <div class="body"><div class="ringbox" style="width:34%">${ring({ size: 340, marks })}</div>
    <div class="debrief-list">${mods.map(m => {
      const played = game.deal.filter(id => card(id).mod === m), others = CARDS.filter(c => c.mod === m && !game.deal.includes(c.id));
      return `<p style="margin:0 0 .2em"><span class="modtag" style="background:${MODULES[m].color}">${esc(MODULES[m].tag)}</span><b>${esc(MODULES[m].name)}</b></p>
        <ul>${played.map(id => { const c = card(id); return `<li><b>${esc(c.title)}</b>: ${esc(c.take.stage)} → ${esc(c.take.cap)}</li>`; }).join('')}
        ${others.length ? `<li class="others">Also: ${others.map(c => esc(c.title)).join(' · ')}</li>` : ''}</ul>`;
    }).join('')}</div></div>`;
}

/* ---------- facilitator controls ---------- */

function controls(game, status) {
  const i = PHASES.indexOf(game.phase);
  const waiting = game.phase === 'place' ? status.filter(s => !s.submitted).length
    : game.phase === 'revote' ? status.filter(s => !s.revoteDone).length : 0;
  const setup = !setupOpen ? '' : `<div class="fac-setup">
    <span class="lbl">New game</span>
    <label title="Keep the laptops that have joined as the same tables. Untick to start with no tables."><input type="checkbox" id="keep" ${status.length ? 'checked' : 'disabled'}> Keep the ${status.length} current table${status.length === 1 ? '' : 's'}</label>
    <span class="lbl">Cards</span>
    ${CARDS.map(c => `<label title="${esc(c.text)}"><input type="checkbox" class="dealbox" value="${c.id}" ${game.deal.includes(c.id) ? 'checked' : ''}> ${modtag(c)}${esc(c.title)}</label>`).join('')}
    <button class="btn" data-act="start">Start new game</button></div>`;
  return `<div class="fac"><span class="lbl">Phase</span>
    ${PHASES.map((p, k) => `<span class="pill ${k === i ? 'on' : ''}">${k + 1}. ${PHASE_LABELS[p]}</span>`).join('')}
    <button class="btn ghost" data-act="back" ${i === 0 ? 'disabled' : ''}>◀ Back</button>
    <button class="btn" data-act="next" data-waiting="${waiting}" ${i === PHASES.length - 1 ? 'disabled' : ''}>${waiting ? `Next ▶ (${waiting} waiting)` : 'Next ▶'}</button>
    <span class="grow"></span>
    <button class="btn ghost" data-act="setup">${setupOpen ? 'Close' : 'New game…'}</button>
    <button class="btn ghost" data-act="forget" title="Remove the facilitator key from this browser">Lock</button>
    ${setup}</div>`;
}

function render() {
  if (!view) return;
  const { game, status, agg, before, after } = view;
  const p = game.phase;
  proj.innerHTML = p === 'lobby' ? lobby(game, status)
    : p === 'place' ? placing(game, status)
    : p === 'reveal' ? reveal(game, agg)
    : p === 'revote' ? revoting(game, status)
    : p === 'revoteReveal' ? revoteResult(game, before, after)
    : debrief(game);
  // Keep the setup panel's unsaved choices while the view refreshes.
  const keep = setupOpen && fac.querySelector('.fac-setup') ? {
    keepTables: fac.querySelector('#keep').checked, deal: [...fac.querySelectorAll('.dealbox')].map(b => b.checked),
  } : null;
  fac.innerHTML = key ? controls(game, status) : '';
  if (keep) {
    if (!fac.querySelector('#keep').disabled) fac.querySelector('#keep').checked = keep.keepTables;
    fac.querySelectorAll('.dealbox').forEach((b, k) => { b.checked = keep.deal[k]; });
  }
  keyform.innerHTML = key ? '' : `<form id="keyf"><input type="password" id="keyin" placeholder="Facilitator key" autocomplete="current-password"> <button class="btn ghost">Unlock</button></form>`;
}

/* ---------- events ---------- */

document.addEventListener('click', async e => {
  const el = e.target.closest('[data-act]');
  if (!el || el.disabled) return;
  const a = el.dataset.act;
  if (a === 'sel') { sel = el.dataset.v; render(); }
  else if (a === 'back') control({ action: 'back' });
  else if (a === 'next') {
    const waiting = Number(el.dataset.waiting);
    if (waiting && !confirm(`${waiting} table${waiting === 1 ? ' has' : 's have'} not finished. Continue without them?`)) return;
    sel = null;
    control({ action: 'next', force: waiting > 0 });
  }
  else if (a === 'setup') { setupOpen = !setupOpen; render(); }
  else if (a === 'forget') { key = null; localStorage.removeItem(KEY_STORE); setupOpen = false; render(); }
  else if (a === 'start') {
    const deal = [...fac.querySelectorAll('.dealbox:checked')].map(b => b.value);
    const keepTables = fac.querySelector('#keep').checked;
    if (view.game.phase !== 'lobby' && !confirm('Start a new game? The current answers are discarded.')) return;
    if (!(await control({ action: 'reset', keep: keepTables, deal }))) { setupOpen = false; sel = null; render(); }
  }
});

document.addEventListener('submit', async e => {
  if (e.target.id !== 'keyf') return;
  e.preventDefault();
  key = document.getElementById('keyin').value.trim();
  if (!key) return;
  if (!(await control({ action: 'check' }))) { localStorage.setItem(KEY_STORE, key); render(); }
});
