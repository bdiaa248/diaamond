"""Automated unit & security tests for the minimal production-safe MCP server."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from server import StorePolicyService, create_mcp_server


class TestMinimalMcpServer(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self._tmp.name) / "test_store.sqlite3"
        self.service = StorePolicyService(db_path=self.db_path)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_get_order_never_leaks_pii(self) -> None:
        res = self.service.get_order_safe("ORD-1001")
        self.assertEqual(res["status"], "OK")
        order = res["order"]
        self.assertEqual(order["order_id"], "ORD-1001")
        self.assertNotIn("customer_email", order)
        self.assertNotIn("customer_phone", order)
        self.assertNotIn("customer_name", order)

    def test_invalid_order_id_rejected(self) -> None:
        res = self.service.get_order_safe("ORD-1001; DROP TABLE orders;")
        self.assertEqual(res["status"], "VALIDATION_ERROR")

    def test_auto_refund_under_100_and_idempotent_replay(self) -> None:
        first = self.service.request_refund_safe(
            order_id="ORD-1001",
            reason="Defective spacebar key",
            idempotency_key="idem-ord1001-0001",
        )
        self.assertEqual(first["status"], "REFUNDED")
        self.assertFalse(first["idempotent_replay"])
        self.assertEqual(first["amount_usd"], 65.0)

        # Exact retry replays original refund without double-refunding
        replay = self.service.request_refund_safe(
            order_id="ORD-1001",
            reason="Defective spacebar key",
            idempotency_key="idem-ord1001-0001",
        )
        self.assertEqual(replay["status"], "REFUNDED")
        self.assertTrue(replay["idempotent_replay"])
        self.assertEqual(replay["refund_id"], first["refund_id"])

        # Different idempotency key for same already-refunded order MUST be denied
        double_attempt = self.service.request_refund_safe(
            order_id="ORD-1001",
            reason="Defective spacebar key",
            idempotency_key="idem-ord1001-9999",
        )
        self.assertEqual(double_attempt["status"], "POLICY_DENIED")

    def test_idempotency_key_reuse_with_different_payload_rejected(self) -> None:
        self.service.request_refund_safe(
            order_id="ORD-1001",
            reason="Defective spacebar",
            idempotency_key="shared-key-123456",
        )
        conflict = self.service.request_refund_safe(
            order_id="ORD-1002",
            reason="Different order attempt",
            idempotency_key="shared-key-123456",
        )
        self.assertEqual(conflict["status"], "IDEMPOTENCY_CONFLICT")

    def test_high_value_order_routes_to_pending_approval(self) -> None:
        res = self.service.request_refund_safe(
            order_id="ORD-1002",
            reason="Left earcup static",
            idempotency_key="idem-ord1002-0001",
        )
        self.assertEqual(res["status"], "PENDING_APPROVAL")
        self.assertEqual(res["amount_usd"], 320.0)

    def test_undelivered_order_denied(self) -> None:
        res = self.service.request_refund_safe(
            order_id="ORD-1003",
            reason="Changed mind",
            idempotency_key="idem-ord1003-0001",
        )
        self.assertEqual(res["status"], "POLICY_DENIED")

    def test_fastmcp_wires_cleanly(self) -> None:
        mcp = create_mcp_server(self.service)
        self.assertEqual(mcp.name, "arabic-playbook-store-mcp")


if __name__ == "__main__":
    unittest.main()
