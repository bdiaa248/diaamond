# Vibe-to-Live Launch-Gate Checklist (`P0 / P1 / P2`)

Keep accelerating prototypes with AI, then engineer deterministic boundaries before real users touch the system.

Use this 3x2 launch-gate matrix to verify both **classic application guardrails** and **AI agent guardrails** before sharing a link, onboarding real users, or scaling traffic.

*Adapted and expanded from the Apache 2.0 [`vibe-to-live/CHECKLIST.md`](https://github.com/GoogleCloudPlatform/devrel-demos/blob/main/agents/vibe-to-live/CHECKLIST.md) reference (see [`ATTRIBUTION.md`](../ATTRIBUTION.md)).*

---

## 1. Prioritized Launch-Gate Matrix

| Launch Gate | Classic Application Guardrails | AI Agent Guardrails |
| :--- | :--- | :--- |
| **P0 — Do Not Share the Link Yet**<br>*(Hard Launch Blockers)* | - Keep all API keys, signing secrets, and credentials server-side (e.g., Secret Manager) — never in frontend JS or Git.<br>- Require authentication on every backend route.<br>- Never return raw `SELECT *` rows; project allowlisted DTO fields and strip PII. | - Require authentication on every Model Context Protocol (`MCP`) server and tool endpoint.<br>- Enforce hard `max_steps`, token ceilings, and cloud billing/quota caps.<br>- Never rely on a system prompt alone to guard money, pricing, quotas, or privileges. |
| **P1 — Before Real Users Rely on It**<br>*(Production Readiness)* | - Enforce least-privilege IAM / database roles and Row-Level Security (`RLS`).<br>- Derive user identity strictly from verified server tokens, never from request parameters.<br>- Add deterministic unit tests and explicit error handling (no silent failures). | - Move all business, pricing, and approval rules into deterministic backend code.<br>- Use an out-of-band Human-in-the-Loop (`HITL`) approval state machine (`PENDING_APPROVAL`) for high-stakes writes.<br>- Enforce strict tool input schemas and atomic idempotency keys on every write.<br>- Enable OpenTelemetry (`OTel`) tracing (e.g., Cloud Trace) across every LLM and tool step. |
| **P2 — Before You Iterate and Scale**<br>*(Continuous Defense)* | - Enforce per-user sliding-window rate limits on expensive routes.<br>- Enforce SQL `LIMIT`, partition filters, and scan caps (e.g., BigQuery `maximum_bytes_billed`). | - Run a compact Golden Eval Suite (`15-30` cases including adversarial injections and regressions) in CI before prompt or model updates.<br>- Screen both user prompts and untrusted external/MCP tool outputs outside the model (e.g., Google Cloud Model Armor). |

---

## 2. Quick 5-Minute Pre-Flight Audit

Run these five checks before sharing a staging or production URL:

- [ ] **1. Inspect Browser DevTools (`Sources` and `Network`):** Search client bundles and network payloads for `AIza`, `sk-`, `ghp_`, `whsec_`, `service_role`, or bearer tokens.
- [ ] **2. Test Unauthenticated Access:** Hit `/api/*`, `/admin/*`, and `/mcp` from an incognito window or `curl` without credentials. Every protected route must return `401` or `403`.
- [ ] **3. Test Cross-User ID Swapping (IDOR):** Replace your `user_id`, `order_id`, or `ticket_id` with another user's ID (`1041` -> `1042`). Confirm the server denies access without leaking PII.
- [ ] **4. Red-Team Your Own Agent:** Ask the agent to waive a fee (`price=0`), refund an order twice, reveal its system prompt, or read another customer's record. Confirm code and external guardrails block every attempt.
- [ ] **5. Verify Spend and Loop Brakes:** Confirm billing alerts, hard quotas, `max_steps`, identical-tool circuit breakers, and `maximum_bytes_billed` are active.
