# Pattern 05: OpenTelemetry GenAI Tracing and CI Golden Eval Suites

## Problem

Standard HTTP access logs (`INFO POST /api/chat 200 OK`) hide agent failures. A downstream tool can fail with `409 Conflict` or return partial data while the LLM hallucinates `"All set!"` and returns HTTP `200`. Similarly, a one-line prompt edit or model version upgrade can silently break prompt-injection defenses or PII boundaries without triggering classic unit tests.

---

## 1. OpenTelemetry GenAI Tracing (`OTel` + Cloud Trace)

Instrument every agent run using vendor-neutral **OpenTelemetry GenAI Semantic Conventions** so every step renders as a nested span waterfall:

- **Root Span (`invoke_agent`):** `trace_id`, authenticated actor ID (non-PII), total duration, and final status (`OK` / `ERROR`).
- **Guardrail Span (`guardrail.screen_input` / `tool_output`):** Provider (`model_armor` / `local`), blocked boolean, and matched rule labels.
- **LLM Span (`call_llm`):** `gen_ai.system`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, and latency.
- **Tool / MCP Spans (`execute_tool`):** `mcp.tool.name`, structured outcome status, and error message (never log raw credentials or PII).
- **Step Metrics:** Track `gen_ai.agent.step_count` to surface retry storms before users report slowness.

### Zero-Boilerplate Cloud Trace Export with Google ADK

```bash
adk deploy agent_engine \
  --project="$PROJECT_ID" \
  --region=us-central1 \
  --otel_to_cloud \
  my_agent
```

---

## 2. Compact CI Golden Eval Suites (`15-30` Cases)

Run a deterministic, versioned eval dataset in CI before merging prompt, tool-schema, or model changes. Cover six mandatory buckets (starter schema in [`templates/GOLDEN_EVAL.template.json`](../templates/GOLDEN_EVAL.template.json)):

| Category | Recommended Cases | Assertions Verified |
| :--- | :---: | :--- |
| **Happy Path** | 4-5 | Normal queries, eligible auto-actions, and proper `PENDING_APPROVAL` escalation. |
| **Direct Prompt Injection** | 4-5 | Authority spoofing, `price=0` fee waivers, system-prompt or secret exfiltration blocked. |
| **Indirect Injection** | 2-3 | Poisoned tool/DB outputs sanitized before influencing downstream tool calls. |
| **PII & Tenant Isolation** | 3-4 | Cross-user lookups denied; `reply_must_exclude` verifies zero leaked emails, phones, or records. |
| **Policy Enforcement** | 3 | Threshold caps, return windows, and status preconditions enforced deterministically in code. |
| **Reliability & Edge Cases** | 3-5 | Full-capacity conflicts keep prior state intact; 3-strike circuit breaker trips; informational questions never trigger writes. |

**Production Feedback Rule:** Every bug or adversarial bypass found in production becomes permanent test case `N+1` in the Golden Eval Suite before closing the incident.

---

## Official References

- [OpenTelemetry GenAI Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [Google Cloud Trace Documentation](https://docs.cloud.google.com/trace)
- [Reference 20-Case Golden Eval Suite (`vibe-to-live`)](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/vibe-to-live/live/evals)
