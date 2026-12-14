// Keep the team docs and production code in the repo but off the public site.
const PRIVATE = ["/docs", "/production", "/README.md"];
export async function onRequest({ request, next }) {
  const path = new URL(request.url).pathname;
  if (PRIVATE.some(p => path === p || path.startsWith(p + "/"))) return new Response("Not found", { status: 404 });
  return next();
}
