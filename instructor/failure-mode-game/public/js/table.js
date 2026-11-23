// The table screen: one laptop per table. The table discusses each card, clicks the
// stage on the ring and picks one capability, then locks in.

import { CAPS, MODULES } from './content.js';
import { MAX_TABLES, PHASE_LABELS, card, complete } from './game.js';
import { bars, claimTable, connect, esc, rememberTable, ring } from './ui.js';

const t = Number(new URLSearchParams(location.search).get('t'));
const app = document.getElementById('app');
const notice = document.getElementById('notice');
let view = null;
let tab = 0;                 // which card the table is looking at
let joinedGame = null;       // game id this laptop has joined

if (!Number.isInteger(t) || t < 1 || t > MAX_TABLES) location.replace('/');
document.getElementById('who').textContent = `· Table ${t}`;
document.title = `Table ${t} · Failure-mode game`;

const say = msg => { notice.textContent = msg || ''; };
const conn = connect({ table: t, onView: v => { view = v; render(); }, onError: say });

async function act(body) {
  const err = await conn.send('table', { t, ...body });
  if (err) { say(err); setTimeout(() => say(''), 4000); }
}

function wait(title, ...lines) {
  return `<div class="wait"><h1>${title}</h1>${lines.map(l => `<p>${l}</p>`).join('')}</div>`;
}

function picker(cur, act) {
  return `<div>${ring({ size: 380, sel: cur.stage, clickable: true }).replace('<svg', `<svg data-act="${act}"`)}
      <p class="choice">${cur.stage ? `Stage: <b>${esc(cur.stage)}</b>` : '<span class="muted">Click the stage where it went wrong.</span>'}</p></div>
    <div><p class="caption">What would have prevented it?</p>
      <div class="caplist">${CAPS.map(k => `<button class="${cur.cap === k ? 'on' : ''}" data-act="${act}" data-cap="${esc(k)}">${esc(k)}</button>`).join('')}</div></div>`;
}

function place(me, deal) {
  if (me.submitted) {
    const left = view.status.filter(s => !s.submitted).length;
    return wait('Locked in ✓', `Waiting for ${left} more table${left === 1 ? '' : 's'}.`, 'Answers stay hidden until every table has locked in.');
  }
  tab = Math.min(tab, deal.length - 1);
  const id = deal[tab], c = card(id), cur = me.answers[id] || {};
  const all = deal.every(x => complete(me.answers[x]));
  const nextTab = deal.findIndex((x, i) => i > tab && !complete(me.answers[x]));
  return `<div class="place">
    <div>
      <p class="muted" style="margin-top:0">Discuss each card at your table. Where on the lifecycle did it go wrong, and which capability would have prevented it?</p>
      <div class="tabs">${deal.map((x, i) => `<button class="${i === tab ? 'on' : ''} ${complete(me.answers[x]) ? 'ok' : ''}" data-act="tab" data-v="${i}">Card ${i + 1}${complete(me.answers[x]) ? ' ✓' : ''}</button>`).join('')}</div>
      <div class="card"><h2>${esc(c.title)}</h2>${esc(c.text)}</div>
      <div class="actions">
        ${all ? `<button class="btn big" data-act="submit">Lock in all ${deal.length} cards</button><span class="muted">You can't change answers after locking in.</span>`
              : `<button class="btn ghost" data-act="tab" data-v="${nextTab >= 0 ? nextTab : (tab + 1) % deal.length}" ${complete(cur) ? '' : 'disabled'}>Next card ▶</button>
                 <span class="muted">${deal.filter(x => complete(me.answers[x])).length} of ${deal.length} placed</span>`}
      </div>
    </div>
    ${picker(cur, 'pick')}
  </div>`;
}

function reveal(me, deal) {
  return `<h2 style="margin-top:0">How your answers compare with the room</h2><p class="muted">Look at the projector for the discussion.</p>
    <div class="compare">${deal.map(id => {
      const a = me.answers[id] || {}, o = view.agg[id];
      return `<div class="card"><h2>${esc(card(id).title)}</h2>
        You: <b>${esc(a.stage || '–')}</b> · <b>${esc(a.cap || '–')}</b><br>
        <span class="muted">${o.stage[a.stage] || 0} of ${o.n} tables chose the same stage, ${o.cap[a.cap] || 0} of ${o.n} the same capability.</span>
        <p class="caption" style="margin-top:12px">Room · stage</p>${bars(o.stage, o.n)}</div>`;
    }).join('')}</div>`;
}

function revote(me, game) {
  if (me.revoteDone) return wait('Vote in ✓', 'Watch the projector.');
  const c = card(game.contestedId);
  return `<div class="place">
    <div>
      <p class="caption">Re-vote</p>
      <p class="muted" style="margin-top:0">The room disagreed most on this card. Talk it over again and vote.</p>
      <div class="card"><h2>${esc(c.title)}</h2>${esc(c.text)}</div>
      <div class="actions"><button class="btn big" data-act="rsubmit" ${complete(me.revote) ? '' : 'disabled'}>Submit vote</button></div>
    </div>
    ${picker(me.revote, 'rpick')}
  </div>`;
}

function debrief(me, deal) {
  return `<h2 style="margin-top:0">Our take</h2><p class="muted">One answer, not the only right one. The projector shows which module covers each card.</p>
    <div class="compare">${deal.map(id => {
      const c = card(id), a = me.answers[id] || {}, m = MODULES[c.mod];
      return `<div class="card" style="border-left-color:${m.color}"><h2><span class="modtag" style="background:${m.color}">${esc(m.tag)}</span>${esc(c.title)}</h2>
        You: ${esc(a.stage || '–')} · ${esc(a.cap || '–')}<br>Our take: <b>${esc(c.take.stage)}</b> · <b>${esc(c.take.cap)}</b>
        <p class="muted" style="margin:8px 0 0">${esc(m.name)}</p></div>`;
    }).join('')}</div>`;
}

function render() {
  const { game, me } = view;
  document.getElementById('phase').textContent = PHASE_LABELS[game.phase];
  // Opening this page joins the game as this table. If the facilitator later starts a
  // new game without keeping the tables, the laptop has to join again (and may get a
  // new number, since other laptops can claim numbers in the meantime).
  if (me && !me.joined && joinedGame === null) {
    joinedGame = game.id;
    conn.send('table', { t, action: 'join' }).then(err => { if (err) joinedGame = null; });
  }
  if (me?.joined) { joinedGame = game.id; rememberTable(game.id, t); }
  const p = game.phase;
  if (!me) app.innerHTML = wait('Connecting…');
  else if (!me.joined && joinedGame !== game.id) {
    tab = 0;
    app.innerHTML = wait('A new game has started', '<button class="btn big" data-act="rejoin">Join the new game</button>');
  }
  else if (p === 'lobby') app.innerHTML = wait(`You're Table ${t}`, 'Wait for the facilitator to start.', '<a href="/">Wrong table?</a>');
  else if (p === 'place') app.innerHTML = place(me, game.deal);
  else if (p === 'reveal') app.innerHTML = me.submitted ? reveal(me, game.deal) : wait('Look at the projector');
  else if (p === 'revote') app.innerHTML = revote(me, game);
  else if (p === 'debrief') app.innerHTML = debrief(me, game.deal);
  else app.innerHTML = wait('Look at the projector');
}

// Picks update the screen at once and are saved in the background.
function pick(kind, field, value) {
  const me = view.me;
  if (kind === 'pick') {
    const id = view.game.deal[tab];
    me.answers[id] = { ...me.answers[id], [field]: value };
    render();
    act({ action: 'pick', card: id, field, value });
  } else {
    me.revote = { ...me.revote, [field]: value };
    render();
    act({ action: 'rpick', field, value });
  }
}

app.addEventListener('click', e => {
  const seg = e.target.closest('path.seg[data-stage]');
  if (seg) return pick(seg.closest('svg').dataset.act, 'stage', seg.dataset.stage);
  const el = e.target.closest('[data-act]');
  if (!el || el.disabled) return;
  const a = el.dataset.act;
  if (el.dataset.cap) pick(a, 'cap', el.dataset.cap);
  else if (a === 'tab') { tab = Number(el.dataset.v); render(); }
  else if (a === 'submit') act({ action: 'submit' });
  else if (a === 'rsubmit') act({ action: 'rsubmit' });
  else if (a === 'rejoin') { el.disabled = true; claimTable().catch(err => { el.disabled = false; say(err.message); }); }
});
app.addEventListener('keydown', e => {
  if ((e.key === 'Enter' || e.key === ' ') && e.target.matches('path.seg[data-stage]')) { e.preventDefault(); e.target.dispatchEvent(new MouseEvent('click', { bubbles: true })); }
});
