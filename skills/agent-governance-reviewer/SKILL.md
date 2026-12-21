---
name: agent-governance-reviewer
description: Performs a deep architecture and security review of AI agent systems covering MCP authentication, least-privilege IAM and Agent Identity, out-of-band HITL approval queues, atomic idempotency, data isolation (RLS/Safe Views), and fail-closed guardrails.
---

# AI Agent Governance Reviewer (`agent-governance-reviewer`)

Use this skill when reviewing pull requests, agent architectures, MCP servers, multi-agent workflows, or data-agent deployments prior to production release.

## Triggers

- Reviewing a new MCP server, ADK/LangGraph agent, or multi-agent A2A workflow
- Auditing permissions, database access, tool schemas, or approval logic in an AI system
- Checking compliance against OWASP Top 10 for LLM and Agentic Applications (`Excessive Agency`, `Confused Deputy`, `Prompt Injection`)

## Review Dimensions (Check All 6)

1. **MCP & Tool Surface Security:**
   - Are network MCP endpoints locked behind authentication (e.g., Cloud Run `--no-allow-unauthenticated`, IAM invoker, or verified OAuth/Bearer token)?
   - Are read and write paths cleanly separated (e.g., `tool_filter` restricting generic DB MCP servers to read-only tools, with writes isolated to narrow, policy-checked functions)?
   - Are arbitrary execution tools (`run_sql`, raw shell, unrestricted HTTP fetch) banned or sandboxed?

2. **Agent Identity & Least-Privilege IAM:**
   - Does each agent run under a dedicated, scoped identity (e.g., `Agent Identity` / dedicated service account) rather than a shared admin key?
   - Are database permissions scoped to curated tables/views rather than raw datasets?
   - In multi-agent or subagent architectures, is each agent restricted strictly to the MCP servers required for its role?

3. **Data Privacy & Cost Governance:**
   - Are sensitive columns (`email`, `phone`, credentials, internal notes) masked or excluded via Safe/Authorized Views and explicit DTO projections?
   - Is Row-Level Security (RLS) or server-derived tenant scoping enforced in the database layer?
   - Are query `LIMIT` clauses, partition filters, and `maximum_bytes_billed` enforced server-side?

4. **Out-of-Band HITL & Atomic Idempotency:**
   - Do sensitive actions write a `PENDING_APPROVAL` record verified by an authenticated human role out-of-band (never approved by user text inside chat)?
   - Do mutating tools enforce atomic transactions (`BEGIN IMMEDIATE` / row locks), unique DB constraints, `idempotency_key`, and request-fingerprint matching?
   - Do multi-step mutations preserve prior state cleanly when a downstream precondition fails (no partial corruption or silent failures)?

5. **Fail-Closed Guardrails & Loop Protection:**
   - Are untrusted user inputs and external tool outputs delimited cleanly and screened outside the model (e.g., Model Armor)?
   - Do conditional workflow routers **fail closed** (explicit allowlist match such as `starts_with("AUTO_APPROVED:")` or deterministic numeric checks; `Else` routes to human review)?
   - Are hard `max_steps` and identical-tool circuit breakers enforced?

6. **Traceability & Regression Protection:**
   - Are LLM calls, tool executions, and guardrail blocks recorded with OpenTelemetry GenAI semantic attributes (without logging raw secrets/PII)?
   - Is every new security policy covered by unit tests and a Golden Eval case?

## Hard Stop Conditions

- Flag any **Fail-Open** branch, **Confused Deputy** risk (untrusted data triggering privileged tools without screening/policy checks), or **Excessive Agency** grant as `CRITICAL — DO NOT MERGE`.
- Never recommend "strengthen the system prompt" as a primary fix for a security or financial boundary; always specify the deterministic code, IAM, or database control required.

## Output Format

Produce a concise PR-ready Architecture Review:
1. **Risk Summary:** Count of `CRITICAL`, `HIGH`, `MEDIUM` findings.
2. **Detailed Findings:** Grouped by the 6 dimensions with exact `file:line`, failure scenario (attack/bug path), and concrete code/config remediation.
3. **Merge Gate Decision:** `APPROVE` | `REQUEST CHANGES (CRITICAL/HIGH blockers)`.
