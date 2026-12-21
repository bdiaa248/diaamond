---
name: vibe-to-live-auditor
description: Audits any web app or AI agent repository against the Vibe-to-Live P0/P1/P2 Launch-Gate Matrix and runs the 5-Minute Pre-Flight Audit to surface exposed secrets, unauthenticated routes/MCP servers, PII leaks, prompt-only policies, and missing cost caps.
---

# Vibe-to-Live Production Auditor (`vibe-to-live-auditor`)

Use this skill before deploying, demoing publicly, or onboarding real users to any AI-assisted prototype or agent application. This skill is strictly an audit pass unless the user explicitly asks to apply remediations afterward.

## Triggers

- "audit this repo before launch", "run vibe-to-live check", "check P0/P1/P2 readiness"
- Pre-launch security review of a prototype built with AI coding tools
- Reviewing an AI agent backend or MCP server for production gaps

## Audit Procedure

Execute all checks in priority order (`P0` blockers first). Cite exact `file:line` evidence for every finding.

### 1. P0 Gate — Launch Blockers (Must Be Zero Before Sharing Any Link)
- **Secret Exposure:** Scan frontend JS/TS, HTML, `.env` files, and tracked config for hardcoded keys (`AIza`, `sk-`, `ghp_`, `whsec_`, `service_role`, `Bearer `, private keys). Verify `.env` is in `.gitignore`.
- **Unauthenticated Endpoints & MCP:** Inspect all HTTP routes (`/api/*`, `/admin/*`) and MCP server endpoints (`/mcp`, SSE/Streamable HTTP, Cloud Run deploy flags such as `--allow-unauthenticated`). Flag any missing auth verification.
- **Raw `SELECT *` & PII Leaks:** Inspect database queries and API/tool serializers. Flag any `SELECT *` returned directly to clients or LLMs without explicit allowlisted DTO projection.
- **Prompt-Only Policies:** Inspect system prompts vs backend code. Flag any financial limit, pricing rule, discount, or privilege boundary stated in a prompt without identical deterministic enforcement in backend code.
- **Unbounded Execution & Spend:** Check for missing `max_steps`, `max_output_tokens`, prompt character ceilings, query `LIMIT`, and cloud billing/quota caps.

### 2. P1 Gate — Pre-User Production Hardening
- **Identity Derivation (IDOR):** Verify `user_id` / `tenant_id` is extracted exclusively from verified server-side session/JWT/IAM tokens — never trusted from request body, query params, or LLM tool arguments.
- **Out-of-Band HITL:** Confirm high-stakes mutations (refunds above cap, tier/role upgrades, deletions) write to a `PENDING_APPROVAL` state machine approved outside the user chat.
- **Strict Schemas & Idempotency:** Verify mutating tools validate input formats strictly, run inside atomic transactions, and require an `idempotency_key` (with payload verification) to prevent duplicate writes.
- **Observability:** Verify structured tracing (e.g., OpenTelemetry GenAI spans / Cloud Trace) covers LLM calls and tool executions so tool errors cannot hide behind HTTP `200 OK`.
- **Automated Tests:** Verify negative security tests (unauthenticated access, cross-user ID swap, policy denial) exist and pass.

### 3. P2 Gate — Scale and Continuous Defense
- **Rate Limits & Data Caps:** Verify per-user sliding-window rate limits, partition filters, and `maximum_bytes_billed` (for warehouse queries).
- **External Guardrails:** Check whether user prompts AND untrusted MCP/external tool outputs are screened outside the model (e.g., Model Armor or dedicated classifier).
- **Golden Eval Suite in CI:** Check for a deterministic 15-30 case eval dataset (happy path + adversarial injections + PII isolation) wired into CI.

## Hard Stop Conditions

- NEVER declare a repo "Production Ready" if any **P0** item fails.
- NEVER mark a check as PASS without inspecting the actual source file or running the verification command. Mark unchecked runtime configs (e.g., live cloud billing alerts) explicitly as `MANUAL_VERIFY`.

## Output Format

Return a crisp Markdown audit report with:
1. **Verdict:** `BLOCKED (P0 failures)` | `NEEDS HARDENING (P1 gaps)` | `READY FOR CONTROLLED ROLLOUT`.
2. **Findings Table:** `Gate (P0/P1/P2) | Check | Status (PASS/FAIL/MANUAL_VERIFY) | Evidence (file:line) | Required Fix`.
3. **5-Minute Pre-Flight Commands:** Exact `curl` / test commands tailored to this repo so the developer can reproduce and verify every fix.
