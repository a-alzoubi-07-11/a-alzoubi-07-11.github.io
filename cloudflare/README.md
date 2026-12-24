# Cloudflare Workers

| File | Worker | Needs |
|-|-|-|
| `chat-worker.js` | `gidsnederland` | Workers AI binding |
| `visitor-counter-worker.js` | `gidsnederland-counter` | KV namespace bound as `COUNTERS` |

Check on 24 December 2026: the live counter Worker still ran the old code (it accepted only the
github.io address) and had no `COUNTERS` binding, so it never counted. To repair it: Workers & Pages →
`gidsnederland-counter` → Edit code → paste `visitor-counter-worker.js` → Deploy; then Settings →
Bindings → Add → KV namespace, variable name `COUNTERS`. The page shows nothing while the Worker fails.
