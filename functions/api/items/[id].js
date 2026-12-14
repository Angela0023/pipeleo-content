// PUT /api/items/:id: save one item. Needs the team password in the x-edit-key header.
export async function onRequestPut({ request, env, params }) {
  if (!env.CONTENT) return Response.json({ error: "Storage is not connected (KV binding CONTENT missing)." }, { status: 503 });
  if (!env.EDIT_PASSWORD || request.headers.get("x-edit-key") !== env.EDIT_PASSWORD) return Response.json({ error: "Wrong password." }, { status: 401 });
  const id = String(params.id || "");
  if (!/^[A-Za-z0-9_-]{1,80}$/.test(id)) return Response.json({ error: "Bad id." }, { status: 400 });
  const text = await request.text();
  if (text.length > 300000) return Response.json({ error: "Too large." }, { status: 413 });
  let doc;
  try { doc = JSON.parse(text); } catch { return Response.json({ error: "Bad JSON." }, { status: 400 }); }
  if (!doc || typeof doc !== "object" || Array.isArray(doc)) return Response.json({ error: "Bad item." }, { status: 400 });
  const cur = JSON.parse((await env.CONTENT.get("overrides")) || '{"items":{}}');
  cur.items[id] = doc;
  await env.CONTENT.put("overrides", JSON.stringify(cur));
  return Response.json({ ok: true });
}
