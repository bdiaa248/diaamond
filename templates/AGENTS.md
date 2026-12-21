# AGENTS.md — Production Coding Agent Constitution

Copy this file to your repository root as `AGENTS.md` (or `CLAUDE.md`) and customize Section 1. Keep it under 120 lines so it preserves context window budget on every turn; link deeper architecture docs on demand.

---

## 1. Stack and Verification Commands

- **Runtime & Framework:** `[Python 3.11 + FastAPI | TypeScript 5 + Next.js]`
- **Data Layer:** `[PostgreSQL | SQLite | BigQuery]`
- **Test Command:** `[pytest -q | python -m unittest discover -v | npm test]`
- **Typecheck & Lint:** `[mypy src/ && ruff check . | npx tsc --noEmit]`

---

## 2. Engineering Invariants

1. **Spec Before Code:** Do not implement non-trivial features or architectural changes without reading `SPEC.md` (or obtaining explicit approval on a short plan first).
2. **No Placeholders or Truncation:** Never emit `TODO`, `pass`, `...`, or incomplete stubs. Deliver complete, runnable code.
3. **Root Cause Only (Zero Band-Aids):** Never suppress errors with silent `try/except: pass` or blind retries. Diagnose the architectural root cause and fail fast on invalid state.
4. **Strict Types:**
   - TypeScript: Never use `any`, `@ts-ignore`, or unchecked casts.
   - Python: Use explicit type annotations (`from __future__ import annotations`, full parameter and return types).
5. **Security and Data Boundaries (`P0 / P1`):**
   - Never hardcode API keys, credentials, or tokens in client code, source files, or Git.
   - Never accept `user_id`, `role`, or `price` from untrusted client payloads or LLM tool arguments; derive identity from verified server tokens and pricing/policy from backend code.
   - Never return raw `SELECT *` rows in APIs or tool responses; project explicit allowlisted DTO fields to prevent PII leaks.
   - Use parameterized queries, explicit `LIMIT` bounds, atomic transactions, and idempotency keys on mutating writes.
6. **Agentic Runtime Guardrails (When Building AI Agents):**
   - Never rely on a system prompt alone to enforce financial, security, or privilege rules.
   - Enforce hard `max_steps`, token limits, rate limits, and identical-tool circuit breakers.
   - Route high-stakes mutations to an out-of-band `PENDING_APPROVAL` human queue rather than executing directly from chat.
   - Screen both user inputs and untrusted external/MCP tool outputs outside the model.

---

## 3. Definition of Done

Before reporting completion, execute and report real output for:
1. Typecheck and linter (`0` errors).
2. Automated tests covering happy paths, validation errors, and negative security cases (`100%` passing).
3. `git diff` review confirming zero leaked secrets, debug logs, or out-of-scope edits.
