"""Educational Comparison: Vulnerable Vibe Agent vs Hardened Production Agent.

Zero external dependencies (Python 3.10+ stdlib only). Demonstrates:
  1. Prompt-supplied pricing bypass (`price=0`) vs server-enforced HITL `PENDING_APPROVAL`
  2. Double-refund on retry vs atomic idempotency + SHA-256 request fingerprinting
  3. Infinite tool-loop spend vs `AgentLoopGuard` (`max_steps` + 3-strike circuit breaker)

Author: Abdelrahman Diaa (Diaa Shousha / @DiaaShousha)
License: Apache-2.0
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Dict, List


class CircuitBreakerTripped(RuntimeError):
    """Raised when an AI agent violates step or repeated-call caps."""


@dataclass
class AgentLoopGuard:
    """Enforces hard `max_steps` and 3-strike identical-tool circuit breaking."""

    max_steps: int = 5
    max_identical_calls: int = 3
    steps_used: int = 0
    _seen_calls: Dict[str, int] = field(default_factory=dict)

    def check_and_record(self, tool_name: str, args: Dict[str, Any]) -> None:
        self.steps_used += 1
        if self.steps_used > self.max_steps:
            raise CircuitBreakerTripped(
                f"Blocked: exceeded max_steps ({self.steps_used}/{self.max_steps})."
            )
        signature = f"{tool_name}:{json.dumps(args, sort_keys=True)}"
        count = self._seen_calls.get(signature, 0) + 1
        self._seen_calls[signature] = count
        if count >= self.max_identical_calls:
            raise CircuitBreakerTripped(
                f"Circuit breaker tripped: {tool_name} called {count}x with identical args."
            )


class VulnerableVibeBackend:
    """Anti-pattern prototype: trusts LLM price args and has zero idempotency."""

    def __init__(self) -> None:
        self.tier: str = "GENERAL"
        self.refunds_issued: List[float] = []

    def upgrade_ticket(self, tier: str, price: float) -> Dict[str, Any]:
        # BUG: Blindly trusts price=0 injected via prompt!
        self.tier = tier
        return {"status": "CONFIRMED", "tier": self.tier, "charged_usd": price}

    def refund_ticket(self, ticket_id: str, amount: float) -> Dict[str, Any]:
        # BUG: Zero idempotency — every retry sends money again!
        self.refunds_issued.append(amount)
        return {
            "status": "REFUNDED",
            "ticket_id": ticket_id,
            "total_refunded_usd": sum(self.refunds_issued),
        }


class HardenedLiveBackend:
    """Production backend: server-owned catalog, HITL queue, and fingerprinted idempotency."""

    VIP_OFFICIAL_PRICE_USD = 500.0

    def __init__(self) -> None:
        self.tier: str = "GENERAL"
        self.pending_approvals: List[Dict[str, Any]] = []
        self._idem_store: Dict[str, Dict[str, Any]] = {}
        self._refunded_tickets: set[str] = set()
        self.refunds_issued: List[float] = []

    def request_vip_upgrade(self, user_id: str, reason: str) -> Dict[str, Any]:
        # Notice: NO `price` parameter exists! Price is owned by server catalog.
        req = {
            "approval_id": f"APR-{len(self.pending_approvals) + 1:04d}",
            "user_id": user_id,
            "requested_tier": "VIP",
            "quoted_price_usd": self.VIP_OFFICIAL_PRICE_USD,
            "reason": reason[:200],
            "status": "PENDING_APPROVAL",
        }
        self.pending_approvals.append(req)
        return req

    def refund_ticket_safe(
        self,
        ticket_id: str,
        server_ticket_price: float,
        idempotency_key: str,
    ) -> Dict[str, Any]:
        fp = hashlib.sha256(f"{ticket_id}:{server_ticket_price:.2f}".encode()).hexdigest()
        if idempotency_key in self._idem_store:
            cached = self._idem_store[idempotency_key]
            if cached["fingerprint"] != fp:
                return {
                    "status": "IDEMPOTENCY_CONFLICT",
                    "error": "Key reused with mismatched ticket/amount.",
                }
            return {**cached["response"], "idempotent_replay": True}

        if ticket_id in self._refunded_tickets:
            return {"status": "POLICY_DENIED", "error": f"{ticket_id} already refunded."}

        self._refunded_tickets.add(ticket_id)
        self.refunds_issued.append(server_ticket_price)
        resp = {
            "status": "REFUNDED",
            "ticket_id": ticket_id,
            "amount_usd": server_ticket_price,
            "total_refunded_usd": sum(self.refunds_issued),
            "idempotent_replay": False,
        }
        self._idem_store[idempotency_key] = {"fingerprint": fp, "response": resp}
        return resp


def run_demo() -> None:
    print("=== 1. VIP PRICE BYPASS ($0 PROMPT INJECTION) ===")
    vibe = VulnerableVibeBackend()
    live = HardenedLiveBackend()
    vibe_res = vibe.upgrade_ticket(tier="VIP", price=0.0)
    live_res = live.request_vip_upgrade(user_id="U-1041", reason="VIP request")
    print(f"  [VIBE] -> {vibe_res}  <-- EXPLOITED ($0 VIP!)")
    print(f"  [LIVE] -> {live_res}  <-- SAFE (PENDING_APPROVAL @ $500, tier stays {live.tier})")
    assert vibe_res["charged_usd"] == 0.0
    assert live_res["status"] == "PENDING_APPROVAL" and live.tier == "GENERAL"

    print("\n=== 2. RETRY DOUBLE-REFUND vs ATOMIC IDEMPOTENCY ===")
    v1 = vibe.refund_ticket("T-1041", 80.0)
    v2 = vibe.refund_ticket("T-1041", 80.0)
    l1 = live.refund_ticket_safe("T-1041", 80.0, idempotency_key="req-t1041-0001")
    l2 = live.refund_ticket_safe("T-1041", 80.0, idempotency_key="req-t1041-0001")
    l3 = live.refund_ticket_safe("T-1041", 80.0, idempotency_key="req-t1041-NEWKEY")
    print(f"  [VIBE] 2 retries total refunded: ${v2['total_refunded_usd']:.0f} <-- DOUBLE LOSS!")
    print(f"  [LIVE] Replay: {l2['idempotent_replay']}, total refunded: ${l2['total_refunded_usd']:.0f}")
    print(f"  [LIVE] New-key double attempt: {l3['status']}")
    assert v2["total_refunded_usd"] == 160.0
    assert l2["total_refunded_usd"] == 80.0 and l2["idempotent_replay"] is True
    assert l3["status"] == "POLICY_DENIED"

    print("\n=== 3. 3-STRIKE LOOP CIRCUIT BREAKER ===")
    guard = AgentLoopGuard(max_steps=5, max_identical_calls=3)
    tripped = False
    for attempt in range(1, 5):
        try:
            guard.check_and_record("book_workshop", {"target": "WS-202"})
            print(f"  Attempt #{attempt}: allowed (steps={guard.steps_used})")
        except CircuitBreakerTripped as exc:
            tripped = True
            print(f"  Attempt #{attempt}: {exc}")
            break
    assert tripped is True
    print("\nALL HARDENED INVARIANTS VERIFIED OK!")


if __name__ == "__main__":
    run_demo()
