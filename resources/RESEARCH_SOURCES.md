# 📚 فهرس المصادر الرسمية والأبحاث (`Verified Official Research Sources`)

> جميع الروابط التالية تم فحصها والتحقق من أنها **مصادر رسمية فعّالة (`HTTP 200`)** لبناء سكريبتات وحلقات [`@DiaaShousha`](https://www.youtube.com/@DiaaShousha) بدقة هندسية وموثوقية عالية (بدون مقالات سطحية).

---

## 1. مكتبة Google Cloud DevRel والـ Codelabs الإنتاجية (Primary Sources)

| المصدر | الرابط الرسمي الموثّق | الاستخدام في السلسلة |
| :--- | :--- | :--- |
| **Vibe-to-Live Launch-Gate Checklist (`P0/P1/P2`)** | https://github.com/GoogleCloudPlatform/devrel-demos/blob/main/agents/vibe-to-live/CHECKLIST.md | S1-E6, S2-E1, `VIBE_TO_LIVE_P0_P1_P2.md` |
| **Vibe-to-Live Full Demo (`vibe/` vs `live/` + Evals)** | https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/vibe-to-live | S2-E1, S2-E3, S2-E5 |
| **DevRel Demos — AI Agents Library (32 Projects)** | https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents | S2-E6 (Command-Z, Safety-Gate, Model Routing, MCP v2, Tenkai) |
| **Codelab 1: Build AI Agents 3 Ways (Foundation)** | https://codelabs.developers.google.com/build-ai-agents-3-ways | S1-E4, S1-E5, S2-E2 |
| **Codelab 2: Build AI Agents 3 Ways for Production** | https://codelabs.developers.google.com/build-ai-agents-3-ways-prod | S2-E3, S2-E4, S2-E5 |

---

## 2. توثيق Google Cloud الرسمي لبناء وتأمين الوكلاء

| الخدمة / المعيار | الرابط الرسمي الموثّق |
| :--- | :--- |
| **Google Cloud Model Armor (Overview & Templates)** | https://docs.cloud.google.com/model-armor/overview |
| **Google Agent Development Kit (`ADK` Docs)** | https://adk.dev/ |
| **ADK MCP Tools Guide** | https://adk.dev/tools-custom/mcp-tools/ |
| **ADK Python Open-Source Repo** | https://github.com/google/adk-python |
| **Gemini Enterprise Agent Platform** | https://docs.cloud.google.com/gemini-enterprise-agent-platform |
| **Agent Runtime / Agent Engine Docs** | https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime |
| **Agent Identity on Runtime (Least-Privilege IAM)** | https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity |
| **Google Cloud Agent Registry** | https://docs.cloud.google.com/agent-registry/overview |
| **BigQuery Data Agents** | https://docs.cloud.google.com/bigquery/docs/create-data-agents |
| **BigQuery Managed Remote MCP Server** | https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp |
| **BigQuery Row-Level Security (`RLS`)** | https://cloud.google.com/bigquery/docs/row-level-security-intro |
| **BigQuery Authorized Views** | https://cloud.google.com/bigquery/docs/authorized-views |
| **BigQuery Cost Best Practices (`maximum_bytes_billed`)** | https://cloud.google.com/bigquery/docs/best-practices-costs |
| **Cloud Run Service-to-Service Auth (Private MCP)** | https://cloud.google.com/run/docs/authenticating/service-to-service |
| **Gemini Enterprise Workflow Builder** | https://docs.cloud.google.com/gemini/enterprise/docs/workflow-builder |
| **Agent Skills in Gemini Enterprise** | https://docs.cloud.google.com/gemini-enterprise/client/team/web/use-skills |
| **Google Cloud Trace** | https://docs.cloud.google.com/trace |

---

## 3. المعايير المفتوحة والأمان العالمي (Open Standards & OWASP)

| المعيار | الرابط الرسمي الموثّق |
| :--- | :--- |
| **Model Context Protocol (`MCP`) Specification** | https://modelcontextprotocol.io/specification |
| **Agent2Agent (`A2A`) Protocol Official Site** | https://a2a-protocol.org/ |
| **OpenTelemetry GenAI Semantic Conventions** | https://opentelemetry.io/docs/specs/semconv/gen-ai/ |
| **OWASP Top 10 for LLM Applications** | https://genai.owasp.org/llm-top-10/ |
| **OWASP Top 10 for Agentic Applications (2026)** | https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ |

---

## 4. أبرز المشاريع المنتقاة داخل `devrel-demos/agents/` للتحليل المتقدم

- **Per-Run Blast Radius & Undo (`command-z`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/command-z
- **3-Stage `PreToolUse` Safety Gate (`safety-gate`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/safety-gate
- **Cost-Aware Model Routing (`governed-model-routing`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/governed-model-routing
- **SRE Governance & Model Armor + BYO MCP (`gemini-agent-sre-governance`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/gemini-agent-sre-governance
- **Code Mode vs Direct MCP (`mcp-v2-gke`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/mcp-v2-gke
- **Scoped Subagents & Eager/Lazy MCP (`declared-subagents-demo` / `local-mcp-demo-plugin`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/declared-subagents-demo
- **Agent Experimentation & Evals (`tenkai` / `inspect-agent-skills-eval`):** https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/tenkai
