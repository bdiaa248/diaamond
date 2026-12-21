# 🔌 Minimal Production-Safe MCP Server (Python + SQLite)

مثال عملي بسيط وشغّال 100% لسيرفر **Model Context Protocol (MCP)** مصمّم خصيصًا للحلقة 4 من سلسلة [`@DiaaShousha`](https://www.youtube.com/@DiaaShousha).

## لماذا هذا المثال مختلف عن أمثلة الـ Vibe Coding؟
بدلًا من إعطاء الموديل أداة `run_sql` عشوائية أو إرجاع `SELECT *` بكل بيانات العملاء، يطبّق هذا السيرفر **4 قواعد إنتاجية أساسية**:
1. **Strict Scoped DTOs (لا `SELECT *`):** الاستعلام يرجّع فقط الحقول الآمنة (`order_id`, `product_name`, `amount_usd`, `status`) ويحجب `customer_email` و`customer_phone` تمامًا.
2. **Input Schema Validation:** التحقق الصارم من صيغة رقم الطلب (`ORD-XXXX`) ومفتاح عدم التكرار (`idempotency_key`).
3. **Deterministic Policy in Python (ليس في البرومبت!):**
   - الاسترداد التلقائي مسموح فقط للطلبات `DELIVERED` وبمبلغ `<= $100` وخلال `<= 14` يومًا.
   - أي طلب فوق `$100` يُحوّل تلقائيًا إلى **`PENDING_APPROVAL`** (بوابة موافقة بشرية) ولا يُنفّذ أبدًا من الشات.
4. **Atomic Idempotency:** تكرار نفس الاستدعاء بنفس الـ `idempotency_key` يرجّع النتيجة الأصلية بدون استرداد مزدوج، واستخدام نفس المفتاح لطلب مختلف يُرفض فورًا.

## التشغيل والاختبار

```bash
# 1. تثبيت حزمة MCP الرسمية (تحتاج Python 3.10+)
pip install -r examples/minimal-mcp-server/requirements.txt

# 2. تشغيل الاختبارات الآلية (تعمل حتى بدون عميل MCP خارجي)
python -m unittest discover -s examples/minimal-mcp-server -v

# 3. تشغيل سيرفر MCP عبر stdio لربطه بـ Claude Desktop / Cursor / Antigravity / ADK
python examples/minimal-mcp-server/server.py
```
