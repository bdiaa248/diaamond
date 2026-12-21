# Minimal Production-Safe MCP Server (Python + SQLite)

A compact, runnable Model Context Protocol (`MCP`) server built with Python `FastMCP` and SQLite that demonstrates secure tool design instead of raw `run_sql` or `SELECT *` prototypes.

## Production Guardrails Demonstrated

1. **Allowlisted Non-PII Projections:** `get_order_status` and `list_orders` project only safe columns (`order_id`, `product_name`, `amount_usd`, `status`, `days_since_delivery`) and never expose `customer_email`, `customer_phone`, or `customer_name`.
2. **Strict Input Validation:** Validates `ORD-XXXX` format, bounded `limit <= 25`, control-character stripping, and required `idempotency_key` length (`8-128` chars).
3. **Deterministic Policy Enforcement in Code:** Self-service refunds succeed only for `DELIVERED` orders `<= $100` within `14` days; orders above `$100` escalate automatically to `PENDING_APPROVAL` for out-of-band human review.
4. **Atomic Idempotency and Request Fingerprinting:** Writes run inside `BEGIN IMMEDIATE` transactions backed by `UNIQUE` constraints and SHA-256 request fingerprints so retries replay safely while mismatched key reuse fails with `IDEMPOTENCY_CONFLICT`.

## Setup and Verification

```bash
# 1. Install the official Python MCP SDK (Python 3.10+)
pip install -r examples/minimal-mcp-server/requirements.txt

# 2. Run the 7 automated unit and security tests
python -m unittest discover -s examples/minimal-mcp-server -v

# 3. Start the MCP server over stdio (compatible with Claude Code, Cursor, ADK)
python examples/minimal-mcp-server/server.py
```
