---
name: rpi-workflow
description: Eliminates Context Rot by enforcing a strict three-phase Research -> Plan -> Implement workflow with compact written handoff artifacts and fresh context boundaries between phases.
---

# Research -> Plan -> Implement Workflow (`rpi-workflow`)

Use this skill for any non-trivial feature, migration, or bug fix touching more than 2 files. Separating exploration, architectural planning, and execution prevents stale tool output and failed attempts from polluting the model context window ("Context Rot").

## Triggers

- Multi-file feature implementations or architectural refactors
- Debugging subtle production bugs across services or agent tools
- User invokes "RPI", "research then plan", or notices degraded accuracy in a long session

## Phase 1 — Research (Strictly Read-Only)

1. **Constraint:** Do NOT edit source code or configuration files in Phase 1.
2. **Investigate:**
   - Locate every file, schema, route, tool definition, and test impacted by the task.
   - Trace the exact runtime data flow with file paths and line ranges.
   - Document existing auth helpers, transaction patterns, naming conventions, and test commands.
   - Flag hidden hazards (race conditions, missing auth checks, unindexed queries, implicit prompt assumptions).
3. **Artifact:** Write a compact, factual brief to `docs/work/RESEARCH.md` (maximum 150 lines).
4. **Gate:** Pause and ask the user to confirm that the codebase understanding is accurate before planning.

## Phase 2 — Plan (Fresh Context Recommended)

1. **Inputs:** Read only `AGENTS.md`, `SPEC.md` (if present), and `docs/work/RESEARCH.md`.
2. **Exploration Mode (3 Options):**
   - Present 3 distinct architectural approaches (e.g., Minimal, Balanced Production, High-Scale).
   - Compare trade-offs across security, latency, complexity, and maintainability, then recommend one option.
3. **Artifact:** Write an actionable `docs/work/PLAN.md` specifying:
   - Exact files to create/modify and exact function/type signatures.
   - Deterministic validation, auth, idempotency, and error handling rules.
   - Exact unit and negative security tests to add.
   - Exact verification commands (`typecheck`, `lint`, `test`) that must exit `0`.
4. **Gate:** Stop and wait for explicit approval of `docs/work/PLAN.md`.

## Phase 3 — Implement and Verify (Fresh Context Recommended)

1. **Inputs:** Read only `AGENTS.md`, `SPEC.md`, and `docs/work/PLAN.md`.
2. **Execute:**
   - Implement strictly within the approved plan; zero out-of-scope refactors, zero placeholders (`TODO`/`pass`), zero `any`/`@ts-ignore`, zero silent `except: pass`.
   - Write all planned happy-path, negative-security, and edge-case tests.
   - Run all verification commands. If anything fails, diagnose and fix the root cause before proceeding.
3. **Context Hygiene Rule (40% Cap):** If session context grows bloated or the same fix fails twice, summarize current state into `docs/work/PLAN.md` and instruct the user to resume in a fresh session.

## Output Format

At the end of Phase 3, output:
- Files changed (path + 1-line summary).
- Exact verification commands executed and their pass/fail outputs.
- Remaining risks or manual review checkpoints.
