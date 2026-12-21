# Pattern 03: Database-Enforced Privacy and Cost Caps (`BigQuery RLS, Safe Views & Byte Limits`)

## Problem

Connecting an AI data agent directly to raw production tables creates two immediate risks:

1. **PII and Restricted-Row Leakage:** LLMs readily generate `SELECT *` queries that return customer emails, phone numbers, billing details, or internal fraud-review records.
2. **Runaway Warehouse Spend (`Denial of Wallet`):** A single LLM-generated SQL query missing partition filters or `LIMIT` clauses can scan terabytes of data in seconds.

---

## Architecture-First Principles

Never ask an LLM prompt to "avoid returning sensitive rows or columns." Enforce privacy and cost limits inside the database engine itself:

1. **Row-Level Security (`RLS`):** Attach row access policies directly on base tables so unauthorized tenants or restricted classifications (e.g., `INTERNAL_FRAUD_REVIEW`) are filtered out before the agent ever sees a result set.
2. **Curated Masked Authorized / Safe Views:** Deny the agent direct access to raw schemas (`raw.*`). Expose only curated views (`curated.v_orders_safe`, `curated.v_customers_safe`) that drop restricted columns and mask contact fields (`ma***@example.com`, `***-***-4821`).
3. **Verified Queries (Trusted SQL):** Provide human-reviewed SQL templates for recurring business KPIs to eliminate join errors and metric drift.
4. **Hard Cost and Row Ceilings:** Require partition predicates, bounded `LIMIT`, and server-enforced byte scan caps on every query job.

---

## Cloud-Native Implementation (BigQuery Data Agents and `QueryJobConfig`)

### 1. BigQuery Data Agent Governance
- Store raw records in an isolated dataset (`shop_raw`) protected with `CREATE ROW ACCESS POLICY`.
- Connect the **BigQuery Data Agent** exclusively to masked Safe Views in `shop_curated`.
- Configure **Maximum bytes billed** (e.g., `1000000000` = ~1 GB) in agent settings so oversized conversational queries abort before incurring charges.

### 2. Programmatic Byte-Cap Enforcement in Python

```python
from __future__ import annotations

from typing import Any, Dict, List
from google.cloud import bigquery


def query_curated_events(
    client: bigquery.Client,
    project_id: str,
    attendee_id: int,
    max_mb: int = 100,
) -> List[Dict[str, Any]]:
    """Run a parameterized, partition-filtered, byte-capped query against a Safe View."""
    job_config = bigquery.QueryJobConfig(
        # Hard server-side cap: BigQuery aborts before scanning beyond this threshold.
        maximum_bytes_billed=max_mb * 1024 * 1024,
        query_parameters=[
            bigquery.ScalarQueryParameter("attendee_id", "INT64", attendee_id),
        ],
    )
    sql = f"""
        SELECT event_id, action, created_at
        FROM `{project_id}.curated.v_event_logs_safe`
        WHERE event_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY)
          AND attendee_id = @attendee_id
        ORDER BY created_at DESC
        LIMIT 50
    """
    return [dict(row) for row in client.query(sql, job_config=job_config).result()]
```

---

## Official References

- [BigQuery Data Agents Documentation](https://docs.cloud.google.com/bigquery/docs/create-data-agents)
- [Use the Managed BigQuery MCP Server](https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp)
- [BigQuery Row-Level Security Introduction](https://cloud.google.com/bigquery/docs/row-level-security-intro)
- [BigQuery Authorized Views](https://cloud.google.com/bigquery/docs/authorized-views)
- [BigQuery Cost Best Practices (`maximum_bytes_billed`)](https://cloud.google.com/bigquery/docs/best-practices-costs)
