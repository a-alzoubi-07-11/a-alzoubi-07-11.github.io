# Cloudflare Workers

| File | Worker | Needs |
|-|-|-|
| `chat-worker.js` | `gidsnederland` | Workers AI binding |
| `visitor-counter-worker.js` | `gidsnederland-counter` | KV namespace bound as `COUNTERS` |
| `admin-worker.js` | `gidsnederland-admin` (owner dashboard, not deployed yet) | KV `gidsnederland-messages` as `MESSAGES`, KV `gidsnederland-counter` as `COUNTERS`, rate limit `LIMIT`, optional `GOOGLE_KEY` (service account JSON with read access to Search Console and Analytics) and `GA4_PROPERTY` (number), secrets `ADMIN_KEY` (16+ characters) and `GITHUB_TOKEN` (fine-grained, this repository only, Contents read and write) |
| `jobs-contact-worker.js` | `gidsnederland-jobs` | KV `gidsnederland-jobs` as `CONTACTS`, KV `gidsnederland-messages` as `MESSAGES` (contact form), rate limits `LIMIT` (10/min per IP) and `FORM_LIMIT` (3/min per IP), request logs off |

Counter Worker deployed on 24 December 2026 from `visitor-counter-worker.js`, with a KV namespace
`gidsnederland-counter` bound as `COUNTERS` and request logs switched off (the privacy page says the
counter stores no visitor data, so keep them off). The page shows nothing while the Worker fails.
