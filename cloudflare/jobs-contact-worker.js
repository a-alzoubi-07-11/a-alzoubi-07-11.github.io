// GET /contact: contact details of approved vacancies (read-only, tools/vacancies.py writes them).
// POST /message: the contact form. The message is kept in MESSAGES for 180 days; the owner reads it there.
const SITE = "https://gidsnederland.nl";
const reply = (body, status) => new Response(JSON.stringify(body), { status, headers: {
  "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex", "Access-Control-Allow-Origin": SITE, "Vary": "Origin" } });
const TOPICS = ["suggestion", "correction", "collaboration", "other"];
async function message(request, env) {
  const { success } = await env.FORM_LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "unknown" });
  if (!success) return reply({ error: "Too many requests" }, 429);
  const text = await request.text();
  let m; try { m = text.length <= 8000 && JSON.parse(text); } catch {}
  const s = (k, max) => typeof m?.[k] === "string" && m[k].trim().length <= max ? m[k].trim() : "";
  const name = s("name", 100), email = s("email", 200), body = s("message", 4000);
  if (!name || !body || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return reply({ error: "Invalid" }, 400);
  if (m.website) return reply({ ok: true }, 200); // hidden field: only bots fill it
  const at = new Date().toISOString();
  await env.MESSAGES.put(at + "-" + crypto.randomUUID().slice(0, 8), JSON.stringify({ at, name, email, topic: TOPICS.includes(m.topic) ? m.topic : "other", lang: ["ar", "nl", "en"].includes(m.lang) ? m.lang : "ar", message: body }), { expirationTtl: 15552000 });
  return reply({ ok: true }, 200);
}
export default {
  async fetch(request, env) {
    const url = new URL(request.url), id = url.searchParams.get("id") || "";
    if (request.headers.get("Origin") !== SITE) return reply({ error: "Origin not allowed" }, 403);
    if (request.method === "POST" && url.pathname === "/message") return message(request, env);
    if (request.method !== "GET" || url.pathname !== "/contact" || !/^[a-z0-9-]{5,80}$/.test(id)) return reply({ error: "Not found" }, 404);
    const { success } = await env.LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") || "unknown" });
    if (!success) return reply({ error: "Too many requests" }, 429);
    const contact = await env.CONTACTS.get(id, "json");
    return contact ? reply(contact, 200) : reply({ error: "Not found" }, 404);
  }
};
