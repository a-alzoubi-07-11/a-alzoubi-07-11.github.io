// Contact details of approved vacancies, shown after a tap. Read-only: tools/vacancies.py writes to the KV namespace, entries expire by themselves.
const SITE = "https://gidsnederland.nl";
const reply = (body, status) => new Response(JSON.stringify(body), { status, headers: {
  "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex", "Access-Control-Allow-Origin": SITE, "Vary": "Origin" } });
export default {
  async fetch(request, env) {
    const url = new URL(request.url), id = url.searchParams.get("id") || "";
    if (request.headers.get("Origin") !== SITE) return reply({ error: "Origin not allowed" }, 403);
    if (request.method !== "GET" || url.pathname !== "/contact" || !/^[a-z0-9-]{5,80}$/.test(id)) return reply({ error: "Not found" }, 404);
    const { success } = await env.LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "unknown" });
    if (!success) return reply({ error: "Too many requests" }, 429);
    const contact = await env.CONTACTS.get(id, "json");
    return contact ? reply(contact, 200) : reply({ error: "Not found" }, 404);
  }
};
