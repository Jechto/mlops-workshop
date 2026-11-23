// Small helpers shared by the API functions.

export function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  });
}

export async function readBody(request) {
  try {
    const body = await request.json();
    return body && typeof body === 'object' ? body : {};
  } catch {
    return {};
  }
}

/** Runs a handler and turns unexpected failures into a JSON 500. */
export async function guarded(fn) {
  try {
    return await fn();
  } catch (err) {
    console.error(err);
    return json({ error: 'Server error. Try again in a moment.' }, 500);
  }
}
