# ⚔️ مثال تعليمي: وكيل مخترق (`Vibe`) مقابل وكيل محصّن (`Live`)

هذا المثال مكتوب بلغة **Python القياسية فقط (Zero `pip install`)** لتجربة 3 ثغرات إنتاجية شهيرة عمليًا ومشاهدة كيف تمنعها الأنماط الهندسية الحتمية:

1. **التلاعب بالتسعير عبر البرومبت (`price=0`):** الوكيل الضعيف يقبل السعر من الـ LLM، بينما الوكيل المحصّن يتجاهل أي سعر ممرر ويحيل الترقية لحالة **`PENDING_APPROVAL`** بسعر الخادم الثابت (`$500`).
2. **الاسترداد المزدوج (`Double Refund`):** الوكيل الضعيف ينفّذ الاسترداد مرتين عند إعادة المحاولة؛ المحصّن يفرض **`idempotency_key` + `SHA-256 Request Fingerprint`**.
3. **حلقة الأدوات اللانهائية (`Denial of Wallet`):** الوكيل المحصّن يطبّق **`AgentLoopGuard` (`max_steps=5` + `3-Strike` Circuit Breaker)** فيفصل الحلقة تلقائيًا!

```bash
python examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py
```
