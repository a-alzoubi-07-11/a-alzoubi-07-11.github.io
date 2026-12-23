// Chat assistant worker "gidsnederland" (Cloudflare Workers AI, binding: AI). Live copy; publish by uploading this file.
const SITE_ORIGIN = "https://gidsnederland.nl";

const headers = {
  "Access-Control-Allow-Origin": SITE_ORIGIN,
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Content-Type": "application/json; charset=utf-8",
};

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers });
    }

    if (request.method === "GET") {
      return new Response("Gids Nederland chatbot API is ready.", { headers });
    }

    if (request.method !== "POST" || url.pathname !== "/chat") {
      return Response.json({ error: "Not found" }, { status: 404, headers });
    }

    if (request.headers.get("Origin") !== SITE_ORIGIN) {
      return Response.json({ error: "Origin not allowed" }, { status: 403, headers });
    }

    try {
      const body = await request.json();
      const messages = Array.isArray(body.messages) ? body.messages : [];

      const conversation = messages
        .filter((m) => ["user", "assistant"].includes(m.role))
        .slice(-8)
        .map((m) => ({
          role: m.role,
          content: String(m.content || "").slice(0, 1500),
        }));

      if (!conversation.length) {
        return Response.json({ error: "اكتب سؤالك أولاً." }, { status: 400, headers });
      }

      const result = await env.AI.run("@cf/google/gemma-4-26b-a4b-it", {
        messages: [
          {
            role: "system",
            content:
              "أنت مساعد موقع Gids Nederland. أجب بلغة المستخدم: العربية أو الهولندية أو الإنجليزية. كن واضحاً، وبحد أقصى 100 كلمة، بنص عادي بلا رموز تنسيق مثل ** أو #. إذا سُئلت عن مبلغ أو حد دخل فلا تكتب رقماً، بل وجّه المستخدم إلى حاسبات الموقع gidsnederland.nl أو الجهة الرسمية. لا تخترع قوانين أو مواعيد أو مبالغ، ولا تدّعِ أنك تحققت من تحديث مباشر. في أسئلة الهجرة أو المال أو الحقوق، نبّه المستخدم إلى مراجعة المصدر الحكومي الرسمي.",
          },
          ...conversation,
        ],
        max_tokens: 600,
        chat_template_kwargs: { enable_thinking: false },
      });

      return Response.json({ reply: result.choices?.[0]?.message?.content || result.response || "لم أتمكن من إنشاء إجابة." }, {
        headers,
      });
    } catch (error) {
      console.error(error);
      return Response.json(
        { error: "تعذر الرد الآن. حاول مرة أخرى لاحقاً." },
        { status: 500, headers }
      );
    }
  },
};
