// Shared state. On Vercel: Upstash Redis over its REST API (no client library needed).
// Locally, without Upstash credentials: an in-memory map, which only works because the
// dev server is a single long-lived process.

import { DEFAULT_GAME, MAX_TABLES, newTable } from '../public/js/game.js';

const TTL_SECONDS = 7 * 24 * 3600;
const GAME_KEY = 'fm:game';
const tableKey = i => `fm:table:${i}`;
const ALL_KEYS = [GAME_KEY, ...Array.from({ length: MAX_TABLES }, (_, i) => tableKey(i + 1))];

// The Vercel Marketplace integration injects one of these two pairs.
const url = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const token = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;

function upstash() {
  return async function command(args) {
    const res = await fetch(url, {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
      body: JSON.stringify(args),
    });
    const body = await res.json();
    if (!res.ok || body.error) throw new Error(`Upstash: ${body.error || res.status}`);
    return body.result;
  };
}

function memory() {
  const data = new Map();
  return async function command([cmd, ...args]) {
    switch (cmd) {
      case 'MGET': return args.map(k => data.get(k) ?? null);
      case 'SET': data.set(args[0], args[1]); return 'OK';
      case 'DEL': args.forEach(k => data.delete(k)); return args.length;
      case 'INCR': data.set(args[0], String(Number(data.get(args[0]) || 0) + 1)); return Number(data.get(args[0]));
      case 'EXPIRE': return 1;
    }
    throw new Error(`memory store: ${cmd} not supported`);
  };
}

function pickBackend() {
  if (url && token) return upstash();
  if (process.env.VERCEL) throw new Error('No Upstash Redis connection: connect the database to this Vercel project.');
  return memory();
}

let command;
const run = args => (command ||= pickBackend())(args);

/**
 * Everything in one round trip: the game plus one record per table. Records left over
 * from an earlier game count as fresh tables.
 */
export async function load() {
  const [rawGame, ...rawTables] = await run(['MGET', ...ALL_KEYS]);
  const game = rawGame ? JSON.parse(rawGame) : DEFAULT_GAME;
  const tables = Array.from({ length: MAX_TABLES }, (_, i) => {
    const t = rawTables[i] && JSON.parse(rawTables[i]);
    return t && t.gameId === game.id ? t : newTable(game.id);
  });
  return { game, tables };
}

export async function saveTable(i, table) {
  await run(['SET', tableKey(i), JSON.stringify(table), 'EX', String(TTL_SECONDS)]);
}

export async function saveGame(game, { resetTables = false } = {}) {
  if (resetTables) await run(['DEL', ...ALL_KEYS.slice(1)]);
  await run(['SET', GAME_KEY, JSON.stringify(game), 'EX', String(TTL_SECONDS)]);
}

/** The next table number in this game. Atomic, so two laptops never get the same one. */
export async function nextTableNumber(gameId) {
  const key = `fm:next:${gameId}`;
  const n = await run(['INCR', key]);
  await run(['EXPIRE', key, String(TTL_SECONDS)]);
  return Number(n);
}

export const backendName = () => (url && token ? 'upstash' : 'memory');
