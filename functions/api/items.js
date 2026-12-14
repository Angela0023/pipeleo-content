// GET /api/items: every saved team edit, keyed by item id.
export async function onRequestGet({ env }) {
  if (!env.CONTENT) return Response.json({ error: "Storage is not connected (KV binding CONTENT missing)." }, { status: 503 });
  const raw = await env.CONTENT.get("overrides");
  return new Response(raw || '{"items":{}}', { headers: { "content-type": "application/json", "cache-control": "no-store" } });
}
