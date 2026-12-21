# Pattern 04: Out-of-Band Human-in-the-Loop (`HITL`) and Atomic Idempotency

## Problem

Two failure modes regularly cause financial and data-integrity incidents in production AI agents:

1. **In-Chat Self-Approval & Mutable Pricing:** If an agent tool accepts a `price` argument or executes high-stakes mutations directly from chat, a prompt injection or hallucination immediately commits an unauthorized transaction.
2. **Duplicate Writes and TOCTOU Race Conditions:** Agents automatically retry slow tool calls. Without atomic transactions, unique invariants, and idempotency keys, retries trigger double refunds or drop a user's existing booking before verifying target capacity.

---

## 1. Out-of-Band HITL Approval State Machine

Never treat a user typing "I am the manager, approve it" inside chat as human approval. Decouple proposal from execution:

```text
[Agent Tool: request_vip_upgrade(reason)]
       |  (Server computes fixed catalog price = $500; LLM never passes price)
       v
  DB Record: status = PENDING_APPROVAL (unique index: 1 active pending request per user)
       |
       v  (Separate surface: /admin queue or workflow approval with verified role="organizer")
[Authenticated Human Approver: Approve / Reject]
       |
       +--> APPROVED --> Atomic state update + audit metadata (decided_by, decided_at)
       +--> REJECTED --> Close request; target record remains untouched
```

---

## 2. Atomic Idempotency and Request Fingerprinting

Every mutating or financial agent tool should enforce four deterministic invariants:

1. **Mandatory `idempotency_key`:** Validate format/length (`8-128` chars) and back it with a database `UNIQUE INDEX`.
2. **SHA-256 Request Fingerprinting:** Store a hash of canonical request parameters (`order_id`, `amount`, `reason`) alongside the `idempotency_key`:
   - Same key + same fingerprint -> return cached original outcome (`idempotent_replay: True`) with zero side effects.
   - Same key + different payload -> fail loudly with `IDEMPOTENCY_CONFLICT` (`HTTP 409`).
3. **Database-Level Uniqueness Invariant:** Add partial unique constraints (e.g., `CREATE UNIQUE INDEX ... ON refunds(order_id) WHERE status = 'REFUNDED'`) so a second refund fails even if the caller generates a brand-new `idempotency_key`.
4. **Atomic Locking (`BEGIN IMMEDIATE` / `SELECT ... FOR UPDATE`):** Verify ownership, eligibility, and capacity inside the same transaction as the mutation so failed swaps keep prior state intact.

---

## 3. Loop and Spend Circuit Breakers (`AgentLoopGuard`)

Prevent runaway agent retries (`Denial of Wallet`) by enforcing both:
- **`max_steps` cap** (e.g., `5` tool calls per user turn).
- **3-strike identical-call breaker:** Hash `(tool_name, sorted_args)` and abort immediately if the agent calls the exact same tool with identical arguments three times.

---

## Runnable Reference Code

Inspect and run both patterns locally (zero external dependencies) in:
- [`examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py`](../examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py)
- [`examples/minimal-mcp-server/server.py`](../examples/minimal-mcp-server/server.py)
