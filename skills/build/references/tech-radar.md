# Tech Radar (Boring Defaults)

Use these boring defaults for `T1` builds for fast local decisions.

| Axis | `T1` Default | Switch / Live-Research Trigger |
| :--- | :--- | :--- |
| **Language & Types** | TypeScript (Node 22+ / Deno 2.9+ with built-in `Deno.serve`, `node:sqlite`, `node:crypto`, `node:assert/strict` / Bun) for web/CLI; Python 3.12+ for data/ML/scripts | Native systems perf (`Rust`/`Go`) or existing repo runtime |
| **Web App / Full-Stack** | Single deployable monolith (Next.js App Router or server-rendered HTML + HTMX / lightweight API) | Separate native mobile/desktop client or verified multi-team split |
| **UI & Styling** | Semantic HTML/CSS or Tailwind + shadcn/ui | Custom design system or native mobile/desktop |
| **HTTP API** | Typed router in the monolith (`Hono`, `Fastify`, or `FastAPI`) with schema validation (`Zod` / `Pydantic`) | Public multi-tenant API requiring OpenAPI/gRPC contract guarantees |
| **Primary Database** | SQLite (single-node / local-first) or managed Postgres (`Drizzle` / `SQLAlchemy` / raw SQL) | Multi-region writes, >single-node IOPS, or specialized graph/TSDB needs (`T2`) |
| **Auth** | Standard managed or library session/OAuth (`Better Auth`, `Auth.js`, or platform auth) using proven primitives — verify current OAuth/session docs | Enterprise SSO/SAML, custom RBAC/ABAC policy engine |
| **Email & Payments** | Resend (email) / Stripe Checkout + webhooks (payments) | Triggers live-research (verify current SDKs & webhook signing) |
| **Background Jobs** | Postgres-backed queue or in-process worker with idempotency keys | High-throughput fan-out / replayable event log (`T2`) |
| **Cache / Rate Limit** | In-memory LRU (single instance) or Postgres until multi-instance; Redis/Valkey once horizontally scaled | Sub-millisecond shared state or distributed locking (`T2`) |
| **Realtime** | Server-Sent Events (SSE) for live server/cross-device updates; polling for low-frequency status | Bidirectional low-latency collaboration (WebSockets + CRDT/OT) |
| **Search** | Postgres Full-Text Search (`tsvector`) / SQLite `FTS5` | Typo-tolerant faceted search at scale or hybrid semantic retrieval |
| **Testing** | Built-in / fast runner (`Vitest`, `pytest`, or stdlib `unittest` for zero-dep Python) + `@playwright/cli` (`playwright-cli` for token-efficient browser E2E/screenshots, or Playwright runner) | Specialized hardware/contract/load testing (`k6` for `T2`) |
| **Code Navigation** | `rg` + `ast-outline` / `ast-bro` (opt-in Power User; `cargo install ast-bro` on Linux) for symbol outlines before full-file reads | Monorepo-wide semantic refactoring (`T2`) |
| **Observability** | Structured JSON logs + health endpoint + error capture | Distributed tracing / OpenTelemetry across multiple services (`T2`) |
| **Packaging & Deploy** | Single binary, Docker container, or managed PaaS (Fly.io / Vercel); bind `0.0.0.0` for LAN multi-device access | Multi-region or strict compliance infra |

## Live-Research Triggers (Verify Primary Sources)

Verify current official documentation before locking a choice when the task involves:
1. **Fast-moving SDKs / AI APIs & major versions** (LLM providers, agent frameworks, billing/payment webhooks, current stable package releases).
2. **Security, auth, or compliance boundaries** (PCI, HIPAA, OAuth token handling).
3. **Any `T2` distributed topology choice** (message brokers, partitioned storage, consensus).
4. **Third-party SaaS pricing or rate limits** that affect build-vs-buy feasibility.
