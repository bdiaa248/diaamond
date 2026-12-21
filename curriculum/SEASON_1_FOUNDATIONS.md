# 🟢 Season 1 — التأسيس ومنهجية البناء الصحيح (`Arabic Agentic AI`)

> **اسم الـ Playlist:** `هندسة الـ AI الصحيح (من الصفر للإنتاج) | Arabic Agentic AI`  
> **القناة:** [`@DiaaShousha`](https://www.youtube.com/@DiaaShousha) | **الأكاديمية:** [`diaashousha.dev/academy`](https://diaashousha.dev/academy)  
> **الإيقاع:** حلقة عميقة واحدة كل أسبوعين (6 حلقات = 12 أسبوعًا).

---

## خريطة المذاكرة والتطبيق العملي لكل حلقة

### الحلقة 1: بطّل تكتب كود بالـ AI قبل ما تشوف الكارثة دي (`Vibe Coding vs SDD`)
- **الحالة:** ✅ منشورة بالفعل على القناة.
- **الهدف التعليمي:** فهم لماذا ينهار الكود المكتوب بالـ Vibe Coding عند أول ضغط حقيقي (`120,000 REQ/SEC`)، وهم السرعة (`10 دقايق كتابة vs 8 ساعات تصليح`)، وقاعدة Brian Kernighan (1978).
- **تطبيق اليوم:** اقرأ [`glossary/ARABIC_GLOSSARY.md`](../glossary/ARABIC_GLOSSARY.md) وحدّد الـ 3 قواعد التي يلتزم بها الـ Senior Developers (Boilerplate / Exploration / خط أحمر على Security & Core Logic).

### الحلقة 2: إزاي تكتب ملف `SPEC.md` قبل أول سطر كود (`Spec-Driven Development`)
- **الهدف التعليمي:** تحويل فكرة الميزة إلى مواصفة هندسية حتمية (Contracts + Business Rules + Edge Cases + P0 Boundaries) قبل فتح أي AI Coding Agent.
- **تطبيق اليوم:** انسخ [`templates/SPEC.template.md`](../templates/SPEC.template.md) و[`templates/AGENTS.template.md`](../templates/AGENTS.template.md) لمشروعك الحالي واكتب مواصفة ميزة واحدة كاملة قبل كتابة أول سطر كود.

### الحلقة 3: ليه الـ AI بيتغبّى معاك في نص المشروع؟ (`Context Engineering & RPI`)
- **الهدف التعليمي:** تشخيص ظاهرة `Context Rot`، وكيف ينهار أداء النماذج حين تتضخم المحادثة بالضوضاء والأخطاء القديمة، ثم حلها عبر منهجية `Research → Plan → Implement` وقاعدة تحميل الأدوات الذكي (`Eager vs Lazy MCP Loading`).
- **تطبيق اليوم:** طبّق دورة كاملة من [`templates/RPI_PROMPTS.md`](../templates/RPI_PROMPTS.md) في 3 جلسات منفصلة على ميزة أو Bug في مشروعك.

### الحلقة 4: الـ USB-C بتاع الذكاء الاصطناعي (`Model Context Protocol - MCP`)
- **الهدف التعليمي:** فهم البروتوكول القياسي الذي يربط الـ LLM بأدواتك وقواعد بياناتك بدون كود توصيل مخصص لكل موديل، مع الفصل الهندسي بين أدوات القراءة فقط وأدوات الكتابة المحكومة بسياسات حتمية.
- **تطبيق اليوم:** شغّل واختبر [`examples/minimal-mcp-server/`](../examples/minimal-mcp-server/) على جهازك ولاحظ كيف يحمي قاعدة البيانات من `SELECT *` ومن الاسترداد غير المصرح به.

### الحلقة 5: ليه Agent واحد مش كفاية؟ (`A2A & Multi-Agent Systems`)
- **الهدف التعليمي:** متى يفشل الـ Single Agent (تضخم البرومبت، خلط الصلاحيات، `Excessive Agency`)، وكيف تصمّم فريق وكلاء معزولين (باحث + مبرمج + مدقق) يتواصلون عبر بروتوكول **Agent2Agent (`A2A`)** مع تسجيل مركزي (`Agent Registry`).
- **تطبيق اليوم:** ارسم خريطة أدوار وصلاحيات لنظام متعدد الوكلاء وتأكّد أن كل وكيل يحصل على أقل صلاحية ممكنة (Least Privilege) بدون أدوات لا يحتاجها.

### الحلقة 6: المشروع الختامي (`Production Capstone — SDD + RPI + MCP`)
- **الهدف التعليمي:** بناء نظام حقيقي من الصفر حتى النشر بدون سطر Vibe Coding واحد: يبدأ بـ `SPEC.md`، ينفّذ عبر `RPI`، يتصل ببياناته عبر `MCP` محمي، ويجتاز فحص الـ `5-Minute Pre-Flight Audit` وبوابات `P0/P1`.
- **تطبيق اليوم:** طبّق [`production-checklists/VIBE_TO_LIVE_P0_P1_P2.md`](../production-checklists/VIBE_TO_LIVE_P0_P1_P2.md) كاملًا على مشروعك الختامي قبل نشر الرابط لأي مستخدم.
