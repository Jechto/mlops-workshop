// Browser helpers shared by the table and projector screens: talking to the API,
// polling, and the drawing helpers (lifecycle ring, bar charts).

import { STAGES } from './content.js';

export const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const pct = x => Math.round(x * 100) + '%';

/**
 * Polls /api/state and calls onView(view) whenever it changes. Actions go through
 * `send`, one at a time, and their response counts as a fresh view.
 */
export function connect({ table = null, onView, onError, interval = 2000 }) {
  let last = '';
  let queue = Promise.resolve();
  let epoch = 0;               // bumped by every action; polls that overlap one are dropped
  let inflight = 0;
  let timer;

  const accept = view => {
    const s = JSON.stringify(view);
    if (s !== last) { last = s; onView(view); }
  };

  async function poll() {
    clearTimeout(timer);
    const started = epoch;
    try {
      const res = await fetch(`/api/state${table ? `?t=${table}` : ''}`, { cache: 'no-store' });
      if (!res.ok) throw new Error((await res.json().catch(() => ({}))).error || `HTTP ${res.status}`);
      const view = await res.json();
      if (started === epoch && !inflight) accept(view);
      onError?.(null);
    } catch (err) {
      onError?.(`Connection problem: ${err.message}. Retrying…`);
    }
    timer = setTimeout(poll, document.hidden ? interval * 5 : interval);
  }
  document.addEventListener('visibilitychange', () => { if (!document.hidden) poll(); });
  // Leaving while clicks are still being saved would drop them, so ask first.
  window.addEventListener('beforeunload', e => { if (inflight) e.preventDefault(); });

  /** POST to /api/<path>. Resolves to the error message, or null on success. */
  function send(path, body, headers = {}) {
    epoch++;
    inflight++;
    const job = queue.then(async () => {
      try {
        const res = await fetch(`/api/${path}`, {
          method: 'POST', headers: { 'Content-Type': 'application/json', ...headers }, body: JSON.stringify(body),
        });
        const data = await res.json().catch(() => ({}));
        if (data.game) accept(stripError(data));
        return res.ok ? null : data.error || `HTTP ${res.status}`;
      } catch (err) {
        return `Connection problem: ${err.message}`;
      } finally {
        epoch++;
        inflight--;
      }
    });
    queue = job;
    return job;
  }

  poll();
  return { send, refresh: poll };
}

function stripError({ error, ...view }) { return view; }

/* Which table this browser is, per game, so the landing page can offer "continue". */
const MINE = 'failure-mode-game:table';
export const rememberTable = (gameId, t) => localStorage.setItem(MINE, JSON.stringify({ gameId, t }));
export function rememberedTable(gameId) {
  try { const m = JSON.parse(localStorage.getItem(MINE)); return m && m.gameId === gameId ? m.t : null; } catch { return null; }
}

/** Asks the server for the next free table number and opens that table's page. */
export async function claimTable() {
  const res = await fetch('/api/table', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{"action":"claim"}' });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
  rememberTable(data.game.id, data.t);
  location.href = `/table?t=${data.t}`;
}

/**
 * The lifecycle ring as SVG: Data at the top, clockwise.
 * counts: {stage: n} shades segments; sel: highlighted stage; clickable: segments carry
 * data-stage; marks: {stage: [{tag, color}]} badges outside the ring.
 */
export function ring({ size = 300, counts = {}, sel = null, clickable = false, marks = null }) {
  const cx = size / 2, cy = size / 2;
  const R = size * (marks ? 0.38 : 0.46), r = size * (marks ? 0.22 : 0.27);
  const max = Math.max(1, ...Object.values(counts));
  const P = (a, rad) => [cx + rad * Math.cos(a * Math.PI / 180), cy + rad * Math.sin(a * Math.PI / 180)];
  let out = `<svg class="ring ${clickable ? 'clickable' : ''}" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" role="img" aria-label="Lifecycle ring">`;
  STAGES.forEach((st, i) => {
    const a0 = -112.5 + i * 45 + 1, a1 = a0 + 43;
    const [x0, y0] = P(a0, R), [x1, y1] = P(a1, R), [x2, y2] = P(a1, r), [x3, y3] = P(a0, r);
    const n = counts[st] || 0, on = sel === st;
    const fill = on ? 'var(--accent)' : n ? `rgba(153,0,0,${0.12 + 0.7 * n / max})` : '#efebe6';
    const dark = on || (n && n / max > 0.5);
    out += `<path class="seg" ${clickable ? `data-stage="${st}" tabindex="0" role="button" aria-label="${st}"` : ''} d="M${x0},${y0} A${R},${R} 0 0 1 ${x1},${y1} L${x2},${y2} A${r},${r} 0 0 0 ${x3},${y3} Z" fill="${fill}" stroke="#fff" stroke-width="2"/>`;
    const [lx, ly] = P(a0 + 21.5, (R + r) / 2);
    out += `<text x="${lx}" y="${ly + (n ? -3 : 4)}" text-anchor="middle" font-size="${size / 28}" font-weight="600" fill="${dark ? '#fff' : '#333'}">${st}</text>`;
    if (n) out += `<text x="${lx}" y="${ly + size / 22}" text-anchor="middle" font-size="${size / 20}" font-weight="700" fill="${dark ? '#fff' : '#990000'}">${n}</text>`;
    (marks?.[st] || []).forEach((mk, j, all) => {
      const [mx, my] = P(a0 + 21.5 + (j - (all.length - 1) / 2) * 11, R + size * 0.06);
      out += `<rect x="${mx - 14}" y="${my - 8}" width="28" height="16" rx="4" fill="${mk.color}"/><text x="${mx}" y="${my + 4}" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">${esc(mk.tag)}</text>`;
    });
  });
  out += `<text x="${cx}" y="${cy - 4}" text-anchor="middle" font-size="${size / 14}" fill="#bbb">↻</text><text x="${cx}" y="${cy + size / 18}" text-anchor="middle" font-size="${size / 30}" fill="#999">a loop, not a line</text></svg>`;
  return out;
}

/** Horizontal bars for {label: count} out of n answers, largest first. */
export function bars(counts, n, cls = '') {
  return Object.entries(counts || {}).sort((a, b) => b[1] - a[1]).map(([k, v]) =>
    `<div class="bar-row"><span>${esc(k)}</span><div class="bar ${cls}"><i style="width:${pct(v / n)}"></i></div><b>${v}</b></div>`).join('')
    || '<span class="muted">No answers</span>';
}
