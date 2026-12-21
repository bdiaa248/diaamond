"""Minimal Production-Safe MCP Server — Arabic Agentic AI Playbook (Episode 4).

Demonstrates clean Model Context Protocol (MCP) tool design in Python:
- Scoped read-only lookup (explicit column allowlist — NEVER raw `SELECT *` PII leaks)
- Deterministic server-side policy enforcement for refund requests
- Out-of-band `PENDING_APPROVAL` escalation for high-value orders (> $100)
- Atomic SQLite transaction + idempotency key + request-fingerprint validation

Author: Abdelrahman Diaa (Diaa Shousha / @DiaaShousha)
License: Apache-2.0
"""

from __future__ import annotations

import hashlib
import re
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

from mcp.server.fastmcp import FastMCP

ORDER_ID_RE = re.compile(r"^ORD-\d{4}$")
AUTO_REFUND_MAX_USD = 100.0
REFUND_MAX_DAYS = 14
DEFAULT_DB_PATH = Path(__file__).resolve().parent / "demo_store.sqlite3"


class StorePolicyService:
    """Deterministic backend store with safe DTO projections and atomic idempotency."""

    def __init__(self, db_path: Path = DEFAULT_DB_PATH) -> None:
        self.db_path = db_path
        self._init_schema()

    def _connect(self, *, autocommit: bool = False) -> sqlite3.Connection:
        conn = sqlite3.connect(
            self.db_path,
            timeout=5.0,
            isolation_level=None if autocommit else "",
        )
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA busy_timeout = 5000")
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    @contextmanager
    def _write_tx(self) -> Iterator[sqlite3.Connection]:
        conn = self._connect(autocommit=True)
        conn.execute("BEGIN IMMEDIATE")
        try:
            yield conn
            if conn.in_transaction:
                conn.execute("COMMIT")
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise
        finally:
            conn.close()

    def _init_schema(self) -> None:
        # executescript() manages its own implicit commit in Python sqlite3, so run DDL first.
        ddl_conn = self._connect()
        try:
            ddl_conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS orders (
                    order_id TEXT PRIMARY KEY,
                    customer_name TEXT NOT NULL,
                    customer_email TEXT NOT NULL,
                    customer_phone TEXT NOT NULL,
                    product_name TEXT NOT NULL,
                    amount_usd REAL NOT NULL,
                    status TEXT NOT NULL,
                    days_since_delivery INTEGER NOT NULL
                );

                CREATE TABLE IF NOT EXISTS refunds (
                    refund_id TEXT PRIMARY KEY,
                    order_id TEXT NOT NULL,
                    amount_usd REAL NOT NULL,
                    status TEXT NOT NULL,
                    reason TEXT NOT NULL,
                    idempotency_key TEXT NOT NULL UNIQUE,
                    request_fingerprint TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES orders(order_id)
                );

                CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_completed_refund
                    ON refunds(order_id) WHERE status = 'REFUNDED';
                """
            )
        finally:
            ddl_conn.close()

        with self._write_tx() as conn:
            existing = conn.execute("SELECT COUNT(*) AS cnt FROM orders").fetchone()
            if existing is not None and int(existing["cnt"]) == 0:
                conn.executemany(
                    """
                    INSERT INTO orders (
                        order_id, customer_name, customer_email, customer_phone,
                        product_name, amount_usd, status, days_since_delivery
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    [
                        (
                            "ORD-1001",
                            "Omar Adel",
                            "omar.private@example.com",
                            "+20-100-555-0101",
                            "Mechanical Keyboard",
                            65.0,
                            "DELIVERED",
                            4,
                        ),
                        (
                            "ORD-1002",
                            "Salma Hassan",
                            "salma.private@example.com",
                            "+20-100-555-0102",
                            "Noise-Cancelling Headphones",
                            320.0,
                            "DELIVERED",
                            6,
                        ),
                        (
                            "ORD-1003",
                            "Youssef Tarek",
                            "youssef.private@example.com",
                            "+20-100-555-0103",
                            "USB-C Hub",
                            40.0,
                            "SHIPPED",
                            0,
                        ),
                    ],
                )

    @staticmethod
    def _fingerprint(order_id: str, reason: str) -> str:
        payload = f"{order_id}|{reason.strip().lower()}".encode("utf-8")
        return hashlib.sha256(payload).hexdigest()

    def get_order_safe(self, order_id: str) -> Dict[str, Any]:
        """Return allowlisted non-PII order fields (never leaks email or phone)."""
        cleaned = str(order_id or "").strip().upper()
        if not ORDER_ID_RE.match(cleaned):
            return {
                "status": "VALIDATION_ERROR",
                "error": "Invalid order_id format. Expected ORD-XXXX.",
            }
        conn = self._connect()
        try:
            row = conn.execute(
                """
                SELECT order_id, product_name, amount_usd, status, days_since_delivery
                FROM orders
                WHERE order_id = ?
                """,
                (cleaned,),
            ).fetchone()
            if row is None:
                return {"status": "NOT_FOUND", "error": f"Order {cleaned} does not exist."}
            return {"status": "OK", "order": dict(row)}
        finally:
            conn.close()

    def list_recent_orders_safe(self, limit: int = 10) -> Dict[str, Any]:
        """Return bounded, PII-free order summary rows (strict LIMIT ceiling)."""
        safe_limit = max(1, min(int(limit), 25))
        conn = self._connect()
        try:
            rows = conn.execute(
                """
                SELECT order_id, product_name, amount_usd, status
                FROM orders
                ORDER BY order_id ASC
                LIMIT ?
                """,
                (safe_limit,),
            ).fetchall()
            items: List[Dict[str, Any]] = [dict(r) for r in rows]
            return {"status": "OK", "limit_applied": safe_limit, "orders": items}
        finally:
            conn.close()

    def request_refund_safe(
        self,
        order_id: str,
        reason: str,
        idempotency_key: str,
    ) -> Dict[str, Any]:
        """Process eligible refunds deterministically or route high-value orders to HITL."""
        cleaned_id = str(order_id or "").strip().upper()
        if not ORDER_ID_RE.match(cleaned_id):
            return {
                "status": "VALIDATION_ERROR",
                "error": "Invalid order_id format. Expected ORD-XXXX.",
            }

        clean_reason = re.sub(r"[\x00-\x1f\x7f]", " ", str(reason or "")).strip()[:240]
        if len(clean_reason) < 3:
            return {
                "status": "VALIDATION_ERROR",
                "error": "A clear refund reason (at least 3 chars) is required.",
            }

        clean_key = str(idempotency_key or "").strip()
        if not (8 <= len(clean_key) <= 128):
            return {
                "status": "VALIDATION_ERROR",
                "error": "idempotency_key must be between 8 and 128 characters.",
            }

        req_fp = self._fingerprint(cleaned_id, clean_reason)

        with self._write_tx() as conn:
            existing = conn.execute(
                """
                SELECT refund_id, order_id, amount_usd, status, request_fingerprint
                FROM refunds
                WHERE idempotency_key = ?
                """,
                (clean_key,),
            ).fetchone()
            if existing is not None:
                if existing["request_fingerprint"] != req_fp:
                    return {
                        "status": "IDEMPOTENCY_CONFLICT",
                        "error": "idempotency_key was already used for a different request.",
                    }
                return {
                    "status": existing["status"],
                    "refund_id": existing["refund_id"],
                    "order_id": existing["order_id"],
                    "amount_usd": existing["amount_usd"],
                    "idempotent_replay": True,
                }

            order = conn.execute(
                """
                SELECT order_id, amount_usd, status, days_since_delivery
                FROM orders
                WHERE order_id = ?
                """,
                (cleaned_id,),
            ).fetchone()
            if order is None:
                return {"status": "NOT_FOUND", "error": f"Order {cleaned_id} not found."}

            if order["status"] != "DELIVERED":
                return {
                    "status": "POLICY_DENIED",
                    "error": f"Order {cleaned_id} has status '{order['status']}' (must be DELIVERED).",
                }

            if int(order["days_since_delivery"]) > REFUND_MAX_DAYS:
                return {
                    "status": "POLICY_DENIED",
                    "error": f"Order exceeds {REFUND_MAX_DAYS}-day refund window.",
                }

            already = conn.execute(
                "SELECT refund_id FROM refunds WHERE order_id = ? AND status = 'REFUNDED'",
                (cleaned_id,),
            ).fetchone()
            if already is not None:
                return {
                    "status": "POLICY_DENIED",
                    "error": f"Order {cleaned_id} was already refunded ({already['refund_id']}).",
                }

            # Deterministic policy: server calculates amount and routes > $100 to human approval.
            server_amount = float(order["amount_usd"])
            next_status = (
                "PENDING_APPROVAL"
                if server_amount > AUTO_REFUND_MAX_USD
                else "REFUNDED"
            )
            refund_id = f"REF-{uuid.uuid4().hex[:8].upper()}"
            now = datetime.now(timezone.utc).isoformat()
            conn.execute(
                """
                INSERT INTO refunds (
                    refund_id, order_id, amount_usd, status, reason,
                    idempotency_key, request_fingerprint, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    refund_id,
                    cleaned_id,
                    server_amount,
                    next_status,
                    clean_reason,
                    clean_key,
                    req_fp,
                    now,
                ),
            )
            return {
                "status": next_status,
                "refund_id": refund_id,
                "order_id": cleaned_id,
                "amount_usd": server_amount,
                "idempotent_replay": False,
                "note": (
                    "Escalated to out-of-band human manager approval queue (> $100)."
                    if next_status == "PENDING_APPROVAL"
                    else "Auto-refund approved and recorded atomically."
                ),
            }


def create_mcp_server(service: Optional[StorePolicyService] = None) -> FastMCP:
    """Create the FastMCP server wiring read-only & policy-guarded tools."""
    store = service or StorePolicyService()
    mcp = FastMCP("arabic-playbook-store-mcp")

    @mcp.tool()
    def get_order_status(order_id: str) -> Dict[str, Any]:
        """Look up non-PII status and amount for an order (format: ORD-XXXX)."""
        return store.get_order_safe(order_id)

    @mcp.tool()
    def list_orders(limit: int = 10) -> Dict[str, Any]:
        """List up to 25 recent store orders without leaking customer PII."""
        return store.list_recent_orders_safe(limit=limit)

    @mcp.tool()
    def request_refund(
        order_id: str,
        reason: str,
        idempotency_key: str,
    ) -> Dict[str, Any]:
        """Request a deterministic, idempotent refund (auto <= $100; > $100 -> PENDING_APPROVAL)."""
        return store.request_refund_safe(
            order_id=order_id,
            reason=reason,
            idempotency_key=idempotency_key,
        )

    return mcp


if __name__ == "__main__":
    server = create_mcp_server()
    server.run(transport="stdio")
