# Verified Official Documentation and Reference Sources

Every URL listed below was verified live (`HTTP 200`) and points to primary official documentation, standards specifications, or reference repositories.

---

## 1. Google Cloud DevRel Demos and Production Codelabs

| Resource | Verified Official URL | Focus |
| :--- | :--- | :--- |
| **Vibe-to-Live Launch-Gate Checklist** | https://github.com/GoogleCloudPlatform/devrel-demos/blob/main/agents/vibe-to-live/CHECKLIST.md | `P0 / P1 / P2` matrix and 5-minute pre-flight audit |
| **Vibe-to-Live Reference Demo (`vibe/` vs `live/`)** | https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/vibe-to-live | Vulnerable vs hardened app, HITL, OTel, 20-case golden evals |
| **DevRel Demos — AI Agents Catalog** | https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents | Reference agent architectures on Google Cloud |
| **Codelab: Build AI Agents 3 Ways** | https://codelabs.developers.google.com/build-ai-agents-3-ways | Code-first ADK + BigQuery MCP, BigQuery Data Agent, Workflow Builder |
| **Codelab: Build AI Agents 3 Ways for Production** | https://codelabs.developers.google.com/build-ai-agents-3-ways-prod | Private Cloud Run MCP, Agent Identity, Model Armor, RLS, Safe Views, HITL |

---

## 2. Google Cloud Platform Documentation

| Service / Capability | Verified Official URL |
| :--- | :--- |
| **Model Armor Overview** | https://docs.cloud.google.com/model-armor/overview |
| **Agent Development Kit (`ADK`) Documentation** | https://adk.dev/ |
| **ADK MCP Tools Guide** | https://adk.dev/tools-custom/mcp-tools/ |
| **ADK Python Open-Source Repository** | https://github.com/google/adk-python |
| **Gemini Enterprise Agent Platform** | https://docs.cloud.google.com/gemini-enterprise-agent-platform |
| **Agent Runtime / Agent Engine** | https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime |
| **Agent Identity on Agent Runtime** | https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity |
| **Google Cloud Agent Registry** | https://docs.cloud.google.com/agent-registry/overview |
| **BigQuery Data Agents** | https://docs.cloud.google.com/bigquery/docs/create-data-agents |
| **Managed BigQuery Remote MCP Server** | https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp |
| **BigQuery Row-Level Security (`RLS`)** | https://cloud.google.com/bigquery/docs/row-level-security-intro |
| **BigQuery Authorized Views** | https://cloud.google.com/bigquery/docs/authorized-views |
| **BigQuery Cost Controls (`maximum_bytes_billed`)** | https://cloud.google.com/bigquery/docs/best-practices-costs |
| **Cloud Run Service-to-Service Authentication** | https://cloud.google.com/run/docs/authenticating/service-to-service |
| **Gemini Enterprise Workflow Builder** | https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder |
| **Agent Skills in Gemini Enterprise** | https://docs.cloud.google.com/gemini-enterprise/client/team/web/use-skills |
| **Google Cloud Trace** | https://docs.cloud.google.com/trace |

---

## 3. Open Standards and Security Frameworks

| Standard / Framework | Verified Official URL |
| :--- | :--- |
| **Model Context Protocol (`MCP`) Specification** | https://modelcontextprotocol.io/specification |
| **Agent2Agent (`A2A`) Protocol** | https://a2a-protocol.org/ |
| **OpenTelemetry GenAI Semantic Conventions** | https://opentelemetry.io/docs/specs/semconv/gen-ai/ |
| **OWASP Top 10 for LLM Applications** | https://genai.owasp.org/llm-top-10/ |
| **OWASP Top 10 for Agentic Applications (2026)** | https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ |

---

## 4. Notable Advanced Reference Projects in `devrel-demos/agents/`

- **Per-Run Blast Radius and Safe Unwind (`command-z`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/command-z
- **Three-Stage `PreToolUse` Safety Gate (`safety-gate`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/safety-gate
- **Governed Model Routing (`governed-model-routing`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/governed-model-routing
- **SRE Incident Governance (`gemini-agent-sre-governance`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/gemini-agent-sre-governance
- **Code Mode vs Direct MCP on GKE (`mcp-v2-gke`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/mcp-v2-gke
- **Scoped Subagent MCP Isolation (`declared-subagents-demo`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/declared-subagents-demo
- **Eager vs Lazy MCP Loading (`local-mcp-demo-plugin`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/local-mcp-demo-plugin
- **Agent Experimentation Framework (`tenkai`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/tenkai
