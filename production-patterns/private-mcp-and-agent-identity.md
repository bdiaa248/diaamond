# 🔐 نمط الإنتاج #2: قفل سيرفرات MCP الخاصة وهوية الوكلاء (`Private MCP & Agent Identity`)

> **الكارثة الشائعة في نماذج الـ Vibe Coding:**  
> المطور يبني سيرفر **MCP** متصل بقاعدة بيانات الطلبات أو الاسترداد ويرفعه على رابط عام بدون مصادقة (`--allow-unauthenticated`). النتيجة؟ أي شخص على الإنترنت يستطيع إرسال طلب `POST /mcp` بـ `curl` وتنفيذ `tools/list` و`issue_refund` مباشرة بدون حتى المرور على الـ AI Agent!

---

## 1. المبدأ الهندسي العام (Architecture-First)

### أ. قفل باب الأدوات (Zero Public Tool Endpoints)
1. **المصادقة الإجبارية (`401 / 403`):** أي سيرفر MCP شبكي يجب أن يرفض كل طلب غير مصادق عليه فورًا.
2. **فصل القراءة عن الكتابة (`Read vs Write Split`):**
   - استخدم أدوات قراءة فقط للاستعلام (`execute_sql_readonly`, `list_table_ids`, `get_table_info`).
   - ممنوع إعطاء الوكيل أداة `run_sql` عشوائية تكتب أو تحذف في قاعدة البيانات.
   - أي عملية كتابة (مثل `issue_refund`) يجب أن تكون أداة ضيقة ومخصصة تتحقق من الملكية والسياسات داخل الكود الحتمي.
3. **التخلص من المفاتيح المشتركة (No Shared God-Keys):**
   - مشاركة مفتاح API واحد أو Service Account واسع الصلاحيات بين 5 وكلاء تعني أن اختراق وكيل واحد يفتح الشركة كلها (**OWASP Excessive Agency**).

### ب. بطاقة هوية مستقلة لكل وكيل (`Agent Identity`) + كتالوج مركزي (`Agent Registry`)
- **Agent Identity:** كل وكيل يحصل على هوية عمل مستقلة (Workload / Agent Principal) يُمنح لها **فقط** صلاحية استدعاء الأدوات التي يحتاجها (Least Privilege).
- **Agent Registry:** بدل كتابة روابط `https://...` ثابتة داخل الكود، يسجّل الفريق كل سيرفر MCP وكل وكيل في سجل مركزي خاضع للحوكمة، فيكتشف الوكيل أدواته المعتمدة بالاسم فقط.

---

## 2. التطبيق العملي على Google Cloud (`Cloud Run MCP + Agent Identity + Agent Registry`)

كما تم تطبيقه في Codelab الإنتاج (`build-ai-agents-3-ways-prod`):

1. **نشر سيرفر MCP خاص على Cloud Run:**
   - استخدم `--no-allow-unauthenticated` عند النشر (أي طلب عام من الإنترنت يرتد فورًا بـ **`HTTP 403 Forbidden`**).
   - سجّل السيرفر في **Agent Registry** (`gcloud agent-registry services create` أو عبر `--functional-type=mcp-server`).

2. **تخصيص هوية للوكيل (`Agent Identity`) على Agent Runtime:**
   - عند نشر وكيل ADK على Agent Runtime (`adk deploy agent_engine --otel_to_cloud`)، يحصل الوكيل على هوية فريدة على صيغة:
     `principal://agents.global.proj-...`
   - نمنح هذه الهوية **فقط** دور `roles/run.invoker` على خدمة `cymbal-orders-mcp` وصلاحية استدعاء **Model Armor** — بدون أي مفاتيح API ثابتة أو كلمات مرور!

3. **تصفية الأدوات على مستوى عميل MCP في ADK:**
   ```python
   # مثال توضيحي لفكرة التقييد (منهجية القراءة فقط في MCP):
   # tool_filter=["execute_sql_readonly", "list_table_ids", "get_table_info"]
   ```
   بهذا نضمن أن طبقة MCP للاستعلام لا تستطيع أبدًا تمرير `INSERT` أو `UPDATE` أو `DELETE`.

---

## 3. مراجع رسمية موثّقة
- [Google Cloud Agent Identity on Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity)
- [Google Cloud Agent Registry Overview](https://docs.cloud.google.com/agent-registry/overview)
- [Cloud Run Service-to-Service Authentication](https://cloud.google.com/run/docs/authenticating/service-to-service)
- [ADK MCP Tools Guide](https://adk.dev/tools-custom/mcp-tools/)
