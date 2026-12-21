# 🤖 AGENTS.md — قالب قواعد الـ AI Coding Agents لمشاريع الإنتاج

> انسخ هذا الملف إلى جذر مشروعك باسم `AGENTS.md` (أو `CLAUDE.md`) وعدّل قسم **Project Stack** بما يناسب مشروعك.
> احفظ هذا الملف **خفيفًا (`< 150` سطر)** حتى لا يستهلك نافذة السياق (Context Window) في كل رسالة، وانقل التوثيق التفصيلي إلى مجلد `docs/`.
>
> *جزء من [`arabic-agentic-ai-playbook`](https://github.com/bdiaa248/arabic-agentic-ai-playbook) — عبدالرحمن ضياء (`@DiaaShousha`)*

---

## 1. Project Stack & Commands (عدّلها لمشروعك)

- **Language / Framework:** `[Python 3.11 + FastAPI / TypeScript + Next.js]`
- **Database:** `[PostgreSQL / SQLite / BigQuery]`
- **Test Command:** `[pytest -q / npm test]`
- **Typecheck / Lint:** `[mypy src/ && ruff check . / npx tsc --noEmit]`

---

## 2. Non-Negotiable Engineering Guardrails

1. **Spec Before Code (SDD):** Never implement a non-trivial feature without reading `SPEC.md` (or proposing a concise plan first for user approval).
2. **Zero Placeholders & Zero Truncation:** Never output `// TODO`, `pass`, `...`, or incomplete stubs. Write complete, runnable, production-ready code.
3. **Zero Band-Aids (Root Cause Only):** Never suppress bugs with silent `try/except: pass` or retry loops without diagnosis. Fix the architectural root cause and fail fast on invalid input.
4. **Strict Typing:**
   - TypeScript: NEVER use `any`, `@ts-ignore`, or unchecked type casts.
   - Python: ALWAYS use strict type hints (`from __future__ import annotations`, explicit return & argument types).
5. **Security & Data Boundaries (P0/P1):**
   - NEVER hardcode API keys, tokens, or secrets in frontend JS, source files, or Git.
   - NEVER trust `user_id` or `price` passed from client requests or LLM tool arguments — derive identity from verified server tokens and pricing/policies from deterministic backend code.
   - NEVER return raw `SELECT *` rows in API responses or LLM tool outputs — always project explicit allowlisted DTO fields (no PII leaks).
   - Always use parameterized SQL queries, `LIMIT` caps, and idempotency keys on financial or mutating writes.
6. **Agentic Safety Boundaries (If Building AI Agents):**
   - Never rely on a system prompt alone to enforce financial, privilege, or security policies.
   - Enforce hard `max_steps`, token limits, and repeat-tool circuit breakers.
   - High-stakes mutations (refunds above threshold, role upgrades, deletions) MUST write to an out-of-band `PENDING_APPROVAL` state machine rather than executing blindly.
   - Screen both user inputs and untrusted external/MCP tool outputs outside the model.

---

## 3. Mandatory Verification Before Reporting Done

Before claiming any task is complete, you MUST run and report real output for:
1. **Typecheck & Lint:** 0 errors.
2. **Automated Tests:** Happy path + negative security/validation tests passing.
3. **Diff Review:** Confirm no unrelated files, secrets, or debug artifacts were left behind.
