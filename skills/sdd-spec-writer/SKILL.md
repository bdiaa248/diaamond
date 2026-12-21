---
name: sdd-spec-writer
description: Enforces Spec-Driven Development (SDD) by producing a concrete, reviewable SPEC.md with explicit data contracts, deterministic business rules, P0/P1 security boundaries, edge cases, and acceptance criteria before any application code is written.
---

# Spec-Driven Development (`sdd-spec-writer`)

Use this skill whenever the user asks to build a new feature, API endpoint, AI agent tool, or non-trivial refactor. Do NOT write or edit application source code until `SPEC.md` is complete and explicitly approved.

## Triggers

- "build feature X", "add endpoint Y", "create an agent tool for Z"
- "write a spec", "start with SDD", "draft SPEC.md"
- Any multi-file implementation where requirements, schemas, or security boundaries are underspecified

## Workflow

1. **Inspect Existing Context (Read-Only):**
   - Check the repository for `AGENTS.md`, existing `SPEC.md`, auth middleware, database schemas, and test runners.
   - Do not invent frameworks, libraries, or tables that conflict with the existing stack.

2. **Resolve Ambiguities Early:**
   - If the request leaves critical decisions open (auth model, pricing/threshold limits, mutating side effects, target scale), ask at most 3 focused questions before drafting.
   - Explicitly declare **Non-Goals (Out of Scope)** so downstream implementation never introduces scope creep.

3. **Draft `SPEC.md` Using This Required Structure:**
   - **1. Problem & Non-Goals:** Single-sentence goal, target actor, and explicit out-of-scope items.
   - **2. Data Contracts (Input/Output Schemas):** Exact field names, types, regex/range bounds, and explicit allowlisted DTO fields (forbid `SELECT *` raw rows).
   - **3. Deterministic Business Rules:** Every financial, privilege, quota, or approval invariant enforced in backend code (never delegated solely to an LLM system prompt).
   - **4. Security & Runtime Boundaries (`P0/P1`):**
     - Auth source (verified server token / IAM principal — never client-supplied `user_id` or `price`).
     - Secrets handling (server-side env / Secret Manager only).
     - Caps: query `LIMIT`, rate limits, `max_steps`, `idempotency_key` for writes.
   - **5. Failure Modes & Edge Cases (Minimum 5):** Concurrency/TOCTOU races, retries/double-writes, downstream timeouts/5xx, prompt/SQL injection, and missing/invalid IDs.
   - **6. Acceptance Criteria:** Concrete automated checks (`happy path`, `401/403` unauthenticated/IDOR negative tests, idempotency replay test, typecheck/lint = 0 errors).

4. **Stop for Human Approval:**
   - Present the drafted `SPEC.md` and wait for explicit sign-off before transitioning to planning or implementation.

## Hard Stop Conditions

- STOP if the user asks to skip directly to coding a security-sensitive or financial mutation without defined authorization and idempotency rules; surface the risk and propose the minimum safe contract.
- NEVER leave placeholder stubs (`TBD`, `TODO`, `handle errors appropriately`) inside `SPEC.md`. Every rule must state the exact status code or state transition.

## Output Format

Write `SPEC.md` to the target feature directory (or repository root) and summarize:
1. Scope and Non-Goals (3 bullets max).
2. Key deterministic invariants and security boundaries locked in.
3. Exact open questions (if any) blocking approval.
