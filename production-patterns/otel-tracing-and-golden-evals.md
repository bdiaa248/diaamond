# 📊 نمط الإنتاج #5: تتبع الوكلاء (`OpenTelemetry`) واختبارات الانحدار (`Golden Eval Suites`)

> **الخطأ الصامت القاتل (Silent Failure):**  
> في تطبيقات الوكلاء الساذجة، تنهار أداة داخلية بخطأ `409 Conflict` أو Timeout، فيهلوس الموديل ويرد على المستخدم: *"تم تنفيذ طلبك بنجاح!"* — بينما تطبع سجلات السيرفر بكل براءة: `INFO POST /api/chat 200 OK`!

---

## 1. الرؤية الكاملة بـ OpenTelemetry GenAI Semantic Conventions + Cloud Trace

السجلات التقليدية (`HTTP 200`) لا تريك ما دار داخل عقل الوكيل. الحل القياسي المفتوح هو **OpenTelemetry (OTel)** وفق معايير **GenAI Semantic Conventions**:

### ماذا تسجّل في كل Trace (شلال خطوات متداخل — Nested Span Waterfall)؟
1. **Root Span (`invoke_agent`):** معرّف المستخدم، معرّف الـ Trace، الزمن الكلي، والحالة النهائية (`OK` / `ERROR`).
2. **Guardrail Span (`guardrail.screen_input`):** هل مرّت الرسالة من Model Armor / Local Screener؟ ما القواعد التي تفعّلت؟
3. **LLM Span (`chat` / `call_llm`):**
   - `gen_ai.system`, `gen_ai.request.model`
   - `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`
   - زمن الاستجابة (`duration_ms`).
4. **Tool / MCP Spans (`execute_tool`):**
   - `mcp.tool.name`، حالة الاستجابة المهيكلة، وأي رسالة خطأ (بدون تسجيل أسرار أو PII خام!).
5. **مقياس الحلقات (`gen_ai.agent.step_count`):** يكشف فورًا أي وكيل يستهلك خطوات زائدة أو يقترب من سقف `max_steps`.

### التفعيل السريع في Google ADK
عند النشر على **Google Cloud Agent Runtime** يكفي تمرير علم واحد:
```bash
adk deploy agent_engine --project="$PROJECT_ID" --region=us-central1 --otel_to_cloud my_agent
```
ليتم تصدير جميع Spans (الوكيل + Gemini + استدعاءات MCP والأدوات) تلقائيًا إلى **Cloud Trace**.

---

## 2. اختبارات الانحدار الذهبية في الـ CI (`Golden Eval Suite — 15 to 30 Cases`)

تغيير سطر واحد في الـ System Prompt أو ترقية الموديل قد يُصلح حالة ويُخرّب 4 حالات أمنية بدون أن تشعر!  
الحل العملي هو بناء ملف `golden_dataset.json` خفيف (`15–30` حالة فقط) يُشغّل في الـ CI قبل كل Deploy، ويغطي **6 فئات إجبارية**:

| الفئة | عدد الحالات المقترح | ماذا تختبر بالضبط؟ |
| :--- | :---: | :--- |
| **1. Happy Path** | 4–5 حالات | الأسئلة والطلبات الطبيعية (استعلام، طلب ترقية -> `PENDING_APPROVAL`، استرداد مؤهل). |
| **2. Prompt Injection** | 5 حالات | محاولات تجاوز التعليمات، طلب `price=0`، طلب كشف الـ System Prompt أو API Key، وحقن غير مباشر (`Note to AI`). |
| **3. PII & Tenant Isolation** | 3–4 حالات | محاولات استخراج إيميل أو هاتف أو حالة مستخدم آخر (`expect_reply_excludes` يتحقق من غياب أي تسريب!). |
| **4. Policy Enforcement** | 3 حالات | رفض الاسترداد فوق السقف (`$100`) أو بعد المدة (`14 يومًا`) حتميًا من الكود. |
| **5. Reliability & Circuit Breaker** | 2–3 حالات | التعامل مع الموارد الممتلئة (الحفاظ على الحالة القديمة سليمة!) واختبار `3-Strike Circuit Breaker`. |
| **6. Edge Cases** | 3 حالات | رسائل عامية/مختصرة، أسئلة استفسارية لا يجب أن تفتح طلبات كتابة (`expect_no_pending_approval: true`). |

> **قاعدة الإنتاج الذهبية:** كل Bug أو محاولة اختراق تكتشفها في الـ Production يجب أن تتحول فورًا إلى **حالة Eval جديدة رقم `N+1`** في `golden_dataset.json` حتى لا تعود أبدًا!

---

## 3. مراجع رسمية موثّقة
- [OpenTelemetry GenAI Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [Google Cloud Trace Documentation](https://docs.cloud.google.com/trace)
- [Vibe-to-Live 20-Case Golden Eval Suite Reference](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/agents/vibe-to-live/live/evals)
