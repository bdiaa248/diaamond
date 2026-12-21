# Attribution & Open-Source Acknowledgments

هذا المستودع (`arabic-agentic-ai-playbook`) هو عمل تعليمي وتأليفي أصلي باللغة العربية من إعداد **عبدالرحمن ضياء (ضياء شوشة / `@DiaaShousha`)**، ويعتمد في بعض الأنماط المرجعية وقوائم فحص الإنتاج على أعمال مفتوحة المصدر وتوثيق رسمي من المجتمع الهندسي العالمي.

نلتزم بالشفافية الكاملة واحترام التراخيص المفتوحة (خاصة **Apache License 2.0**)، ولا ننسخ أي كود حرفيًا دون إعادة صياغة تعليمية أصلية ونسب واضح للمصدر:

---

## 1. Google Cloud Developer Relations (`devrel-demos` & Codelabs — Apache 2.0)

- **Vibe-to-Live Launch-Gate Checklist & Demo (`agents/vibe-to-live`):**
  - المصدر: [GoogleCloudPlatform/devrel-demos — `agents/vibe-to-live`](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/vibe-to-live)
  - القائمة المرجعية: [`CHECKLIST.md`](https://github.com/GoogleCloudPlatform/devrel-demos/blob/main/agents/vibe-to-live/CHECKLIST.md)
  - السياق: المحاضرة التقنية **"From Vibe to Live: What Breaks When Vibecoded Apps and Agents Meet Real Users"** (DevFest Cairo 2026 — Amina Mansour / Google Cloud Developer Relations).
  - الترخيص الأصلي: Apache License 2.0 (`Copyright 2026 Google LLC`).
  - ما استلهمناه وأعدنا صياغته بالعربي: مصفوفة `P0 / P1 / P2` (Classic App vs AI Agent Guardrails)، فحص ما قبل الإطلاق في 5 دقائق، ونمط المقارنة التعليمية بين تطبيق `Vibe` وتطبيق `Live`.

- **Google Cloud Codelabs — Building AI Agents 3 Ways:**
  - التأسيس: [Build AI Agents 3 Ways with Google Cloud](https://codelabs.developers.google.com/build-ai-agents-3-ways)
  - الإنتاج والأمان: [Build AI Agents 3 Ways for Production with Google Cloud](https://codelabs.developers.google.com/build-ai-agents-3-ways-prod)
  - ما استلهمناه: منهجية المسارات الثلاثة (`ADK + MCP`, `BigQuery Data Agents`, `Low-Code Workflow Builder`)، أنماط `Agent Identity`، `Model Armor`، `BigQuery RLS & Safe Views`، و`Fail-Closed Approval Branching`.

- **مشاريع مرجعية أخرى في `GoogleCloudPlatform/devrel-demos/agents/`:**
  - `command-z` (Per-Run Blast Radius & Safe Unwind)، `safety-gate` (3-Stage `PreToolUse` Gate)، `governed-model-routing`، `mcp-v2-gke`، `tenkai`، `declared-subagents-demo`، و`local-mcp-demo-plugin`.

---

## 2. المعايير والبروتوكولات المفتوحة (Open Standards)

- **Model Context Protocol (MCP):** [modelcontextprotocol.io](https://modelcontextprotocol.io/specification) — بروتوكول مفتوح لربط النماذج بالأدوات ومصادر البيانات.
- **Agent2Agent Protocol (A2A):** [a2a-protocol.org](https://a2a-protocol.org/) — معيار مفتوح للتواصل والتنسيق بين الوكلاء المستقلين.
- **Google Agent Development Kit (ADK):** [google.github.io/adk-docs](https://google.github.io/adk-docs/) & [github.com/google/adk-python](https://github.com/google/adk-python) (Apache 2.0).
- **OpenTelemetry GenAI Semantic Conventions:** [opentelemetry.io/docs/specs/semconv/gen-ai](https://opentelemetry.io/docs/specs/semconv/gen-ai/) (CNCF / Apache 2.0).
- **OWASP GenAI Security Project:** [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) & [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) (CC BY-SA 4.0).
- **تأصيل هندسة البرمجيات:** Brian W. Kernighan & P. J. Plauger, *The Elements of Programming Style* (1978).

---

*أي تعديل أو ترجمة أو مثال تعليمي داخل هذا المستودع يحمل مسؤوليته التعليمية كاملة المؤلف (`@DiaaShousha`)، ولا يُعد منتجًا رسميًا صادرًا عن Google LLC أو أي جهة أخرى.*
