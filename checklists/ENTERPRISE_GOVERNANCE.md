# Enterprise AI Agent Governance Readiness Checklist

Use this checklist when moving from a single standalone agent to multi-team, multi-agent deployments operating against enterprise data and financial or operational APIs.

---

## 1. Identity, Registry, and Least Privilege

- [ ] **Dedicated Agent Identity:** Every deployed agent runs under its own unique IAM principal (e.g., `Agent Identity` on Agent Runtime or a dedicated service account) rather than shared credentials.
- [ ] **Scoped Tool Permissions:** Each agent is granted `invoker` / `toolUser` access strictly to the specific MCP servers and tables required by its role (mitigating OWASP `Excessive Agency`).
- [ ] **Centralized Agent Registry:** All approved agents and MCP servers are registered and discovered through a governed catalog rather than hardcoded URLs.
- [ ] **Subagent Isolation:** In multi-agent graphs, subagents inherit only allowlisted MCP servers and never receive broad global tool access by default.

## 2. Data Privacy and Cost Boundaries

- [ ] **Database-Enforced Access Control:** Row-Level Security (`RLS`) restricts sensitive or internal rows (e.g., fraud investigations, other tenants) in the database engine before the LLM ever receives results.
- [ ] **Curated Masked Views:** Data agents query authorized/safe views that mask emails, phone numbers, and regulated fields rather than raw tables.
- [ ] **Read/Write Separation:** Generic database MCP servers are filtered to read-only tools (`execute_sql_readonly`, `list_table_ids`, `get_table_info`); mutations execute only through narrow, policy-checked backend endpoints.
- [ ] **Hard Scan and Budget Caps:** Every warehouse query enforces partition filters, `LIMIT`, and `maximum_bytes_billed`; LLM execution enforces `max_steps`, token limits, and tiered model routing where appropriate.

## 3. Guardrails, HITL, and Fail-Closed Execution

- [ ] **External Input and Tool-Output Screening:** Both user prompts and untrusted MCP/external tool responses are screened outside the LLM (e.g., Model Armor safety templates) to neutralize direct and indirect prompt injection (`Confused Deputy`).
- [ ] **Fail-Closed Branching:** Automated approval routers match explicit allowlist conditions (deterministic backend fields or strict prefixes) and default all unknown, missing, or malformed outputs to human review.
- [ ] **Out-of-Band Human Approval (`HITL`):** High-impact actions persist `PENDING_APPROVAL` and require an authenticated human approver on a separate admin/workflow surface with audit fields (`decided_by`, `decided_at`).
- [ ] **Atomic Idempotency and Safe Unwind:** All mutating tools execute inside atomic transactions with unique constraints, `idempotency_key` + request fingerprinting, and `run_id` attribution for blast-radius auditing and recovery.

## 4. Observability and Continuous Evaluation

- [ ] **OpenTelemetry GenAI Tracing:** Every run emits nested spans (`invoke_agent`, guardrail checks, `call_llm`, `execute_tool`) exported to Cloud Trace or an OTel backend without logging raw secrets or PII.
- [ ] **CI Golden Eval Gate:** A versioned golden evaluation suite (`15-30+` cases spanning happy path, adversarial injection, PII isolation, and policy denial) blocks deployment on regression.
- [ ] **Incident-to-Eval Feedback Loop:** Every production bug or bypass attempt is converted into a permanent regression case before closing the incident.
