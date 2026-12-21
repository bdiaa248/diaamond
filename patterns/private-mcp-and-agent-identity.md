# Pattern 02: Private MCP Servers and Least-Privilege Agent Identity

## Problem

Rapid prototypes routinely expose backend Model Context Protocol (`MCP`) servers at public URLs (`--allow-unauthenticated`) or attach broad admin API keys to every agent. If an MCP server is public, any attacker can invoke `tools/list` and mutating tools directly with `curl`, bypassing the LLM completely. If multiple agents share one over-privileged service account, compromising a single agent exposes the entire backend (`OWASP Excessive Agency`).

---

## Architecture-First Principles

1. **Authenticate Every Tool Endpoint:** Every network-accessible MCP endpoint must reject unauthenticated traffic with `HTTP 401` or `403`.
2. **Separate Read-Only Discovery from Policy-Checked Writes:**
   - Restrict generic database MCP servers strictly to read-only operations (`execute_sql_readonly`, `list_table_ids`, `get_table_info`).
   - Ban arbitrary `run_sql` or raw shell execution tools in customer-facing agents.
   - Isolate state mutations inside narrow, schema-validated functions that enforce authorization and business rules in deterministic code.
3. **One Identity per Agent (`Least Privilege`):** Provision a dedicated identity per agent and grant permissions only to the exact MCP endpoints, datasets, and guardrail services that agent requires.
4. **Centralized Discovery (`Agent Registry`):** Register approved agents and MCP servers in a governed registry instead of scattering hardcoded service URLs across prompts and repositories.

---

## Cloud-Native Implementation (Google Cloud Run + Agent Identity + Agent Registry)

1. **Lock Down Cloud Run MCP Servers:**
   - Deploy custom MCP servers with `--no-allow-unauthenticated`. Public internet requests fail closed with `HTTP 403 Forbidden`.
   - Register the service in **Agent Registry** (`--functional-type=mcp-server` or `gcloud agent-registry services create`).
2. **Assign Dedicated Agent Identity on Agent Runtime:**
   - Deploying an ADK agent to Agent Runtime provisions a distinct principal (`principal://agents.global.proj-...`).
   - Grant `roles/run.invoker` exclusively on the target MCP service plus Model Armor invoke permission — zero static API keys or shared secrets.
3. **Client-Side Tool Allowlisting in ADK:**

```python
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

bq_mcp_tools = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="https://bigquery.googleapis.com/mcp",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
        timeout=30.0,
    ),
    header_provider=get_mcp_auth_headers,
    tool_filter=["execute_sql_readonly", "list_table_ids", "get_table_info"],
)
```

---

## Official References

- [Google Cloud Agent Identity on Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)
- [Google Cloud Agent Registry Overview](https://docs.cloud.google.com/agent-registry/overview)
- [Cloud Run Service-to-Service Authentication](https://cloud.google.com/run/docs/authenticating/service-to-service)
- [ADK MCP Tools Guide](https://adk.dev/tools-custom/mcp-tools/)
