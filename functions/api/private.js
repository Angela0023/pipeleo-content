// Saved changes for the Private tab. The browser encrypts them, so this only ever stores ciphertext.
// Writing needs a token derived from the tab password; only its hash is kept here.
const HASH = "2dd07258141e1ab47587b34ad9ff9cad669b5f93da8aa1144643e862a1227032";
const no = (error, status) => Response.json({ error }, { status });
export async function onRequestGet({ env }) {
  if (!env.CONTENT) return no("Storage is not connected.", 503);
  return new Response((await env.CONTENT.get("private")) || "{}", { headers: { "content-type": "application/json", "cache-control": "no-store" } });
}
export async function onRequestPut({ request, env }) {
  if (!env.CONTENT) return no("Storage is not connected.", 503);
  const h = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(request.headers.get("x-write") || ""));
  if ([...new Uint8Array(h)].map(x => x.toString(16).padStart(2, "0")).join("") !== HASH) return no("Not allowed.", 401);
  const text = await request.text();
  if (text.length > 400000) return no("Too large.", 413);
  let j; try { j = JSON.parse(text); } catch { return no("Bad data.", 400); }
  if (typeof j.i !== "string" || typeof j.c !== "string") return no("Bad data.", 400);
  await env.CONTENT.put("private", JSON.stringify({ i: j.i, c: j.c }));
  return Response.json({ ok: true });
}
