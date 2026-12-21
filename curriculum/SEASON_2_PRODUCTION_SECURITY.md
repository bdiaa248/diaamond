# 🔴 Season 2 — هندسة الوكلاء للإنتاج والأمان (`Production AI Agents & Cloud Security`)

> **اسم الـ Playlist:** `هندسة وكلاء الـ AI للإنتاج والأمان | Production AI Agents & Cloud Security`  
> **القناة:** [`@DiaaShousha`](https://www.youtube.com/@DiaaShousha) | **الأكاديمية:** [`diaashousha.dev/academy`](https://diaashousha.dev/academy)  
> **الفلسفة التحريرية:** **Architecture-First + Cloud-Native** — نشرح المبدأ الهندسي العام أولًا ثم نطبّقه على معمارية **Google Cloud** الإنتاجية (`Model Armor`, `ADK`, `Private Cloud Run MCP`, `BigQuery RLS`, `Cloud Trace`, `Agent Registry`).

---

## خريطة الحلقات الست (6 حلقات إنتاجية)

### S2-E1: من Vibe إلى Live — خريطة الإطلاق من جوجل (`Vibe-to-Live Launch Gate`)
- **المفاهيم:** مقارنة عملية حية بين تطبيق مخترق (`vibe/`) وتطبيق محصن (`live/`)، مصفوفة `P0 / P1 / P2` (Classic App vs AI Agent Guardrails)، وفحص الـ 5 دقائق قبل مشاركة الرابط.
- **المصدر المرجعي:** [`devrel-demos/agents/vibe-to-live`](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/vibe-to-live) (`CHECKLIST.md`).
- **الملف المرتبط:** [`production-checklists/VIBE_TO_LIVE_P0_P1_P2.md`](../production-checklists/VIBE_TO_LIVE_P0_P1_P2.md).

### S2-E2: بناء AI Agents بـ 3 طرق عملية — ومتى تختار كل طريق؟ (`ADK vs BigQuery Data Agent vs Low-Code`)
- **المفاهيم:**
  1. **Way 1 — Code-First (`ADK + MCP`):** تحكم هندسي كامل وقواعد بيزنس حتمية ببايثون.
  2. **Way 2 — Data-First (`BigQuery Data Agents`):** تحليل محادثي مباشر على مستودع البيانات مع `Verified Queries`.
  3. **Way 3 — Low-Code Platform (`Workflow Builder`):** تنسيق متعدد الوكلاء مع مستندات السياسات وبوابات الموافقة البشرية.
- **المصدر المرجعي:** [`build-ai-agents-3-ways`](https://codelabs.developers.google.com/build-ai-agents-3-ways).

### S2-E3: صد هجمات `Prompt Injection` والـ `Jailbreaks` خارج الموديل (`Model Armor Safety Templates`)
- **المفاهيم:** ثغرات `OWASP LLM01 / LLM06`، مشكلة `Confused Deputy`، هجمات `Indirect Prompt Injection` القادمة من مخرجات أدوات MCP، وتطبيق **Model Armor Safety Templates** + تغليف البيانات غير الموثوقة + التفرع الآمن (`Fail-Closed`).
- **المصدر المرجعي:** [`build-ai-agents-3-ways-prod`](https://codelabs.developers.google.com/build-ai-agents-3-ways-prod) + `vibe-to-live/live/guardrails.py`.
- **الملف المرتبط:** [`production-patterns/model-armor-safety-templates.md`](../production-patterns/model-armor-safety-templates.md).

### S2-E4: قفل الباب على الـ AI — هوية الوكلاء، `Private MCP`، وحماية قواعد البيانات (`Agent Identity & BigQuery RLS`)
- **المفاهيم:** إغلاق سيرفر MCP أمام الإنترنت العام (`--no-allow-unauthenticated` -> `403`)، إعطاء كل وكيل بطاقة هوية مستقلة (`Agent Identity`) مع `Agent Registry`، وحماية BigQuery بـ **Row-Level Security (RLS)** و**Masked Authorized Views** وسقف التكلفة `maximum_bytes_billed`.
- **المصدر المرجعي:** [`build-ai-agents-3-ways-prod`](https://codelabs.developers.google.com/build-ai-agents-3-ways-prod) (`#3, #4, #5`).
- **الملفات المرتبطة:** [`production-patterns/private-mcp-and-agent-identity.md`](../production-patterns/private-mcp-and-agent-identity.md) و[`production-patterns/bigquery-rls-and-safe-views.md`](../production-patterns/bigquery-rls-and-safe-views.md).

### S2-E5: إنهاء الفشل الصامت والـ Double-Refund (`OTel Tracing, Golden Evals, HITL & Idempotency`)
- **المفاهيم:** لماذا سجلات `HTTP 200 OK` عمياء أمام أعطال الوكلاء، تتبع كل خطوة LLM/Tool بـ **OpenTelemetry GenAI Semantic Conventions + Cloud Trace**، بناء **Golden Eval Suite (15–30 حالة في CI)**، طوابير **Out-of-Band HITL (`PENDING_APPROVAL`)**، **Atomic Idempotency**، و**3-Strike Circuit Breaker**.
- **المصدر المرجعي:** `vibe-to-live` (`telemetry.py`, `limits.py`, `evals/`, `policy.py`).
- **الملفات المرتبطة:** [`production-patterns/hitl-and-atomic-idempotency.md`](../production-patterns/hitl-and-atomic-idempotency.md)، [`production-patterns/otel-tracing-and-golden-evals.md`](../production-patterns/otel-tracing-and-golden-evals.md)، و[`examples/vulnerable-vs-hardened-agent/`](../examples/vulnerable-vs-hardened-agent/).

### S2-E6: عمليات الوكلاء المتقدمة — التراجع الآمن وتوفير التكلفة (`Command-Z`, `Safety-Gate`, `Model Routing`)
- **المفاهيم:** زر التراجع لكل جلسة وكيل (`Per-Run Blast Radius & Safe Unwind`) بدون مسح بيانات المستخدمين المتزامنين، بوابات `PreToolUse` ثلاثية المراحل (`Static <5ms -> Fast -> Pro`)، وتوجيه الموديلات المحكوم (`Tier 0 -> Workhorse -> Frontier`) لتقليل التكلفة.
- **المصادر المرجعية:** `devrel-demos/agents/` (`command-z`, `safety-gate`, `governed-model-routing`, `mcp-v2-gke`).
