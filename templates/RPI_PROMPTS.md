# RPI_PROMPTS.md — Research -> Plan -> Implement Prompts

Long, mixed coding chats degrade model accuracy as stale tool outputs, failed attempts, and unrelated files accumulate ("Context Rot"). Split non-trivial work into three isolated phases, passing only a compact Markdown artifact between sessions.

---

## Phase 1: Research (Read-Only)

Run this first on any existing codebase. Do not allow edits during exploration.

```text
You are a Staff Software Engineer conducting a strictly read-only research pass.
RULE: Do NOT edit files or write implementation code yet.

Goal: Investigate everything required to implement [feature or bug fix] as specified in `SPEC.md`.

Tasks:
1. Identify all files, schemas, routes, MCP tools, and tests affected by this change.
2. Trace the current end-to-end data flow with exact file paths and line numbers.
3. Document existing auth helpers, transaction patterns, error conventions, and test commands.
4. Surface hidden risks: race conditions, missing auth checks, unindexed queries, PII leaks, or breaking contracts.

Output: Write a concise factual report to `docs/work/RESEARCH.md` (max 150 lines) and list any unresolved questions.
```

**Human Checkpoint 1:** Read `docs/work/RESEARCH.md`. Correcting a wrong assumption here takes 60 seconds and prevents hundreds of lines of misguided code.

---

## Phase 2: Plan (Fresh Session)

Start a clean session with only `AGENTS.md`, `SPEC.md`, and `docs/work/RESEARCH.md`.

```text
You are a Principal Software Architect designing an implementation plan.
RULE: Do NOT modify application source files yet.

Inputs: `AGENTS.md`, `SPEC.md`, and `docs/work/RESEARCH.md`.

Tasks:
1. Propose 3 distinct architectural approaches (Minimal, Balanced Production, High-Scale). Compare security, complexity, latency, and maintainability, then recommend ONE option.
2. Write an actionable `docs/work/PLAN.md` specifying:
   - Exact files to create or modify and exact function/schema signatures.
   - Deterministic backend validation, authorization, idempotency, and error handling rules.
   - Automated tests to add (happy path, unauthenticated/IDOR negative tests, idempotency, edge cases).
   - Exact verification commands (`typecheck`, `lint`, `test`) that must pass with exit code 0.

Stop and wait for my explicit approval before coding.
```

**Human Checkpoint 2:** Verify the architectural decision and confirm every security and business invariant is in code, not in a prompt.

---

## Phase 3: Implement and Verify (Fresh Session)

Start a clean session with only `AGENTS.md`, `SPEC.md`, and the approved `docs/work/PLAN.md`.

```text
You are a Senior Engineer executing the approved `docs/work/PLAN.md`.

Rules:
1. Implement strictly within `docs/work/PLAN.md` and `AGENTS.md`. Avoid out-of-scope refactors.
2. Zero placeholders (`TODO`, `pass`, `...`), zero `any` / `@ts-ignore`, zero silent `except: pass`.
3. Write the implementation and all planned unit + negative security tests in atomic steps.
4. Run all verification commands. Fix root causes on any failure before continuing.
5. Report: files changed, exact verification command outputs, and any edge cases requiring manual review.
```

---

## Context Hygiene Rules

- **40% Reset Rule:** If a session exceeds ~40-50% context utilization or repeats the same mistake twice, checkpoint state into `docs/work/PLAN.md` and resume in a fresh session.
- **One Task per Cycle:** Keep each RPI pass scoped to one vertical slice or bug.
- **No Blind Accepts:** Review `git diff` line by line; never merge security or core-logic code you cannot explain.
