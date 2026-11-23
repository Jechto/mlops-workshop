// Local stand-in for Vercel: serves public/ and routes /api/<name> to api/<name>.js.
// Without Upstash env vars the state lives in this process's memory.
//   npm run dev            -> http://localhost:3000 (facilitator key "dev")
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join, normalize } from 'node:path';
import { backendName } from './lib/store.js';

const PORT = Number(process.env.PORT) || 3000;
const ROOT = join(import.meta.dirname, 'public');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.ico': 'image/x-icon' };
const API = {
  state: await import('./api/state.js'),
  table: await import('./api/table.js'),
  facilitator: await import('./api/facilitator.js'),
};

async function api(name, req, res) {
  const handler = API[name]?.[req.method];
  if (!handler) return send(res, 404, 'text/plain', 'Not found');
  const chunks = [];
  for await (const c of req) chunks.push(c);
  const request = new Request(`http://localhost${req.url}`, {
    method: req.method, headers: req.headers, body: chunks.length ? Buffer.concat(chunks) : undefined,
  });
  const response = await handler(request);
  res.writeHead(response.status, Object.fromEntries(response.headers));
  res.end(Buffer.from(await response.arrayBuffer()));
}

async function file(path, res) {
  let rel = normalize(decodeURIComponent(path)).replace(/^(\.\.[/\\])+/, '');
  if (rel === '/') rel = '/index.html';
  if (!extname(rel)) rel += '.html';          // cleanUrls, as in vercel.json
  try {
    send(res, 200, TYPES[extname(rel)] || 'application/octet-stream', await readFile(join(ROOT, rel)));
  } catch {
    send(res, 404, 'text/plain', 'Not found');
  }
}

function send(res, status, type, body) {
  res.writeHead(status, { 'Content-Type': type, 'Cache-Control': 'no-store' });
  res.end(body);
}

createServer((req, res) => {
  const { pathname } = new URL(req.url, 'http://localhost');
  const m = pathname.match(/^\/api\/([a-z]+)$/);
  (m ? api(m[1], req, res) : file(pathname, res)).catch(err => { console.error(err); send(res, 500, 'text/plain', 'Server error'); });
}).listen(PORT, () => console.log(`http://localhost:${PORT}  (state: ${backendName()})`));
