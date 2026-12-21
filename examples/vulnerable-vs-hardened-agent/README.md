# Vulnerable vs Hardened AI Agent Guard Demo

A zero-dependency Python 3.10+ script comparing an insecure prototype backend (`VulnerableVibeBackend`) against a deterministic production backend (`HardenedLiveBackend`) across three high-frequency agent failure modes:

1. **Prompt-Supplied Pricing Bypass (`price=0`):** The vulnerable backend accepts a price parameter directly from the LLM; the hardened backend removes the `price` argument completely, enforces the server catalog price (`$500`), and queues `PENDING_APPROVAL` for out-of-band human sign-off.
2. **Retry Double-Refund vs Atomic Idempotency:** Retrying the vulnerable refund tool drains funds twice; the hardened backend enforces `idempotency_key` replay, SHA-256 payload fingerprinting, and single-refund invariants.
3. **Runaway Retry Loops (`Denial of Wallet`):** Demonstrates `AgentLoopGuard` enforcing hard `max_steps=5` and a 3-strike identical-tool circuit breaker.

## Run

```bash
python examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py
```
