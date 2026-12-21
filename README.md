# 🤖 Arabic Agentic AI Playbook — دليل هندسة وكلاء الذكاء الاصطناعي للإنتاج

> **أول مرجع عربي مفتوح المصدر لهندسة الذكاء الاصطناعي الإنتاجي (Agentic AI Engineering)** — قوالب جاهزة، قوائم إطلاق، أنماط أمان وحوكمة، وأكواد شغالة من الصفر حتى الـ Production.

بإشراف وتطوير: **عبدالرحمن ضياء (ضياء شوشة / `Diaa Shousha`)**  
[![YouTube](https://img.shields.io/badge/YouTube-@DiaaShousha-EF4444?style=flat-square&logo=youtube)](https://www.youtube.com/@DiaaShousha)
[![Academy](https://img.shields.io/badge/Academy-diaashousha.dev%2Facademy-10B981?style=flat-square)](https://diaashousha.dev/academy)
[![Portfolio](https://img.shields.io/badge/Website-diaashousha.dev-0F172A?style=flat-square)](https://diaashousha.dev)
[![License](https://img.shields.io/badge/License-Apache%202.0-3B82F6?style=flat-square)](./LICENSE)

---

## 🎯 لماذا هذا المستودع؟

أغلب المحتوى العربي المتاح حاليًا يتعامل مع الذكاء الاصطناعي كـ **برومبتات عشوائية (Vibe Coding)** تنجح في ديمو مدته 15 دقيقة، وتنهار فور وصول أول 100 مستخدم حقيقي أو أول محاولة **Prompt Injection**.

هذا الريبو هو **المرجع العملي المصاحب لسلسلة يوتيوب [`@DiaaShousha`](https://www.youtube.com/@DiaaShousha)** وأكاديمية **[`diaashousha.dev/academy`](https://diaashousha.dev/academy)**، لنقل المبرمج العربي من «نسخ كود لا يفهمه» إلى **هندسة أنظمة ووكلاء AI جاهزين للإنتاج والأمان**:

- **Architecture-First:** المبدأ الهندسي أولًا (يعمل على أي سحابة أو بيئة محلية).
- **Cloud-Native Production Reference:** تطبيق احترافي مستلهم من معمارية **Google Cloud DevRel** (`ADK`, `Model Armor`, `Private Cloud Run MCP`, `BigQuery RLS`, `OpenTelemetry`, `A2A`).
- **أدوات جاهزة للاستخدام اليوم:** انسخ القوالب (`SPEC.md`, `AGENTS.md`, `RPI_PROMPTS.md`)، طبّق الـ Launch Gate Checklist، وشغّل أمثلة البايثون فورًا.

---

## 🗺️ خريطة المواسم والحلقات (Curriculum Roadmap)

### 🟢 Season 1 — التأسيس ومنهجية البناء الصحيح (`Arabic Agentic AI`)
*Playlist:* **هندسة الـ AI الصحيح (من الصفر للإنتاج) | Arabic Agentic AI** — [التفاصيل الكاملة](./curriculum/SEASON_1_FOUNDATIONS.md)

| الحلقة | الموضوع | القالب / الكود المرتبط | الحالة |
| :---: | :--- | :--- | :---: |
| **01** | بطّل تكتب كود بالـ AI قبل ما تشوف الكارثة دي (`Vibe Coding vs SDD`) | [القاموس الهندسي](./glossary/ARABIC_GLOSSARY.md) | ✅ منشورة على [`@DiaaShousha`](https://www.youtube.com/@DiaaShousha) |
| **02** | إزاي تكتب ملف `SPEC.md` قبل أول سطر كود (`Spec-Driven Development`) | [`SPEC.template.md`](./templates/SPEC.template.md) · [`AGENTS.template.md`](./templates/AGENTS.template.md) | 🔜 الحلقة القادمة |
| **03** | ليه الـ AI بيتغبّى في نص المشروع؟ (`Context Rot` + `RPI`) | [`RPI_PROMPTS.md`](./templates/RPI_PROMPTS.md) | 📅 مخططة |
| **04** | الـ USB-C بتاع الذكاء الاصطناعي: بناء سيرفر **MCP** في 10 دقايق | [`examples/minimal-mcp-server/`](./examples/minimal-mcp-server/) | 📅 مخططة |
| **05** | ليه Agent واحد مش كفاية؟ (`A2A` & Multi-Agent Systems) | [خريطة Season 1](./curriculum/SEASON_1_FOUNDATIONS.md) | 📅 مخططة |
| **06** | المشروع الختامي: نظام إنتاجي كامل بـ `SDD + RPI + MCP` | [`VIBE_TO_LIVE_P0_P1_P2.md`](./production-checklists/VIBE_TO_LIVE_P0_P1_P2.md) | 📅 مخططة |

### 🔴 Season 2 — هندسة الوكلاء للإنتاج والأمان (`Production AI Agents & Cloud Security`)
*Playlist:* **هندسة وكلاء الـ AI للإنتاج والأمان | Production AI Agents & Cloud Security** — [التفاصيل الكاملة](./curriculum/SEASON_2_PRODUCTION_SECURITY.md)

| الحلقة | الموضوع | المرجع والنمط في الريبو |
| :---: | :--- | :--- |
| **S2-01** | من Vibe إلى Live: مصفوفة `P0 / P1 / P2` وفحص الـ 5 دقايق | [`VIBE_TO_LIVE_P0_P1_P2.md`](./production-checklists/VIBE_TO_LIVE_P0_P1_P2.md) |
| **S2-02** | بناء AI Agents بـ 3 طرق (`ADK` vs `BigQuery Data Agent` vs `Low-Code`) | [`SEASON_2_PRODUCTION_SECURITY.md`](./curriculum/SEASON_2_PRODUCTION_SECURITY.md) |
| **S2-03** | صد هجمات `Prompt Injection` و`Jailbreaks` بـ **Model Armor** | [`model-armor-safety-templates.md`](./production-patterns/model-armor-safety-templates.md) |
| **S2-04** | هوية الوكلاء (`Agent Identity`)، `Private MCP`، و`BigQuery RLS` | [`private-mcp-and-agent-identity.md`](./production-patterns/private-mcp-and-agent-identity.md) · [`bigquery-rls-and-safe-views.md`](./production-patterns/bigquery-rls-and-safe-views.md) |
| **S2-05** | إنهاء الفشل الصامت: `OTel Tracing`، `Golden Evals`، `HITL` و`Idempotency` | [`hitl-and-atomic-idempotency.md`](./production-patterns/hitl-and-atomic-idempotency.md) · [`otel-tracing-and-golden-evals.md`](./production-patterns/otel-tracing-and-golden-evals.md) |
| **S2-06** | عمليات الوكلاء المتقدمة: `Command-Z Undo`، `Safety-Gate`، وتوجيه الموديلات | [`RESEARCH_SOURCES.md`](./resources/RESEARCH_SOURCES.md) |

---

## ⚡ البدء السريع (Quickstart في دقيقتين)

### 1) استنساخ المكتبة
```bash
git clone https://github.com/bdiaa248/arabic-agentic-ai-playbook.git
cd arabic-agentic-ai-playbook
```

### 2) طبّق منهجية SDD + RPI على مشروعك الآن
1. انسخ [`templates/SPEC.template.md`](./templates/SPEC.template.md) إلى جذر مشروعك باسم `SPEC.md` واملأ الأقسام قبل كتابة أول سطر كود.
2. انسخ [`templates/AGENTS.template.md`](./templates/AGENTS.template.md) إلى مشروعك باسم `AGENTS.md` لضبط قواعد الوكيل البرمجي (`Claude Code`, `Antigravity`, `Cursor`, `Codex`).
3. استخدم برومبتات [`templates/RPI_PROMPTS.md`](./templates/RPI_PROMPTS.md) لتقسيم العمل إلى `Research → Plan → Implement` بدون `Context Rot`.
4. قبل نشر أي تطبيق للجمهور، راجع [`production-checklists/VIBE_TO_LIVE_P0_P1_P2.md`](./production-checklists/VIBE_TO_LIVE_P0_P1_P2.md).

### 3) جرّب الأمثلة العملية فورًا (Python 3.10+)
```bash
# 1. تشغيل اختبارات سيرفر MCP المصغّر (الحلقة 4)
python -m unittest discover -s examples/minimal-mcp-server -v

# 2. تشغيل مقارنة الوكيل المخترق مقابل المحصّن (Idempotency + HITL + Circuit Breaker)
python examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py
```

---

## 📂 هيكل المستودع (Repository Architecture)

```text
arabic-agentic-ai-playbook/
├── README.md                                  # الواجهة الرئيسية وخريطة المواسم
├── LICENSE                                    # رخصة Apache 2.0
├── ATTRIBUTION.md                             # نسب المصادر المفتوحة ومكتبات Google Cloud DevRel
├── curriculum/
│   ├── SEASON_1_FOUNDATIONS.md                # خريطة ومذاكرة الموسم الأول (6 حلقات)
│   └── SEASON_2_PRODUCTION_SECURITY.md        # خريطة ومذاكرة الموسم الثاني (6 حلقات)
├── templates/
│   ├── SPEC.template.md                       # قالب Spec-Driven Development الإنتاجي
│   ├── RPI_PROMPTS.md                         # برومبتات Research -> Plan -> Implement
│   └── AGENTS.template.md                     # دستور وقواعد الـ AI Coding Agents
├── production-checklists/
│   └── VIBE_TO_LIVE_P0_P1_P2.md               # مصفوفة الإطلاق P0/P1/P2 + اختبار الـ 5 دقايق
├── production-patterns/
│   ├── model-armor-safety-templates.md        # صد Prompt Injection ومخرجات MCP غير الموثوقة
│   ├── private-mcp-and-agent-identity.md      # قفل MCP على Cloud Run وهوية الوكلاء المستقلة
│   ├── bigquery-rls-and-safe-views.md         # حماية البيانات بـ RLS وSafe Views وسقف التكلفة
│   ├── hitl-and-atomic-idempotency.md         # الموافقات البشرية Out-of-Band ومنع التكرار المالي
│   └── otel-tracing-and-golden-evals.md       # تتبع OpenTelemetry واختبارات Golden Evals في CI
├── examples/
│   ├── minimal-mcp-server/                    # سيرفر MCP عملي بـ Python + اختبارات وحدة شغالة
│   └── vulnerable-vs-hardened-agent/          # مثال مقارنة كود Vibe مخترق مقابل كود Live محصّن
├── glossary/
│   └── ARABIC_GLOSSARY.md                     # قاموس عربي مبسّط بدقة هندسية وتشبيهات واقعية
└── resources/
    └── RESEARCH_SOURCES.md                    # فهرس الروابط الرسمية الموثّقة (Google Cloud, MCP, A2A, OWASP, OTel)
```

---

## 👤 عن المؤلف (About the Author)

**عبدالرحمن ضياء (ضياء شوشة / Abdelrahman Diaa)** — مهندس GeoAI و Spatial ML، مؤسس **VEXL**، حاصل على المركز الثالث عالميًا في مسابقة **UNEP & Tongji University GESC 2026** بشنغهاي (من بين 574 فريقًا)، المركز الثاني عربيًا في مسابقة **كلمات للمياه** (مرشح مؤتمر الأمم المتحدة للمياه 2026)، المركز الرابع جمهوريًا في **Cairo Univ AI Nexus 2026**، مساهم رسمي في نواة **OpenStreetMap** (`osm-search/Nominatim` PR #4047)، وطالب بجامعة القاهرة ومنحة التبادل الدولي `MO:VE` بجامعة فيليبس ماربورغ بألمانيا.

- 🌐 الموقع والأكاديمية: [https://diaashousha.dev/academy](https://diaashousha.dev/academy)
- ▶️ قناة يوتيوب: [https://www.youtube.com/@DiaaShousha](https://www.youtube.com/@DiaaShousha)
- 💻 GitHub: [https://github.com/bdiaa248](https://github.com/bdiaa248)

---

## 🤝 المساهمة وحقوق النسب

- إذا وجدت هذا المرجع مفيدًا، ادعمه بـ **Star ⭐** وشاركه مع فريقك.
- جميع الأنماط المستلهمة من **Google Cloud DevRel**، **OWASP**، **OpenTelemetry**، و**Anthropic MCP** منسوبة بشفافية كاملة في ملف [`ATTRIBUTION.md`](./ATTRIBUTION.md).
