# ⚖️ نمط الإنتاج #4: الموافقات البشرية (`Out-of-Band HITL`) ومنع التكرار المالي (`Atomic Idempotency`)

> **مثالان حقيقيان يدمران أي وكيل مالي في الـ Production:**  
> 1. **الترقية أو الاسترداد المباشر من الشات:** لو الأداة تسمح للوكيل بتمرير `price=0` أو تنفيذ Refund بقيمة `$500` مباشرة، فأي خطأ استنتاجي أو Prompt Injection يكلفك خسارة مالية فورية.  
> 2. **إعادة المحاولة والسباق الزمني (`Retries & TOCTOU Race Conditions`):** وكلاء الـ AI يعيدون استدعاء الأدوات عند بطء الشبكة؛ بدون **Idempotency Key + معاملة ذرّية (`Atomic Transaction`)** سيصدر الوكيل عمليتي Refund لنفس التذكرة، أو يحذف مقعد المستخدم في ورشة قديمة قبل التأكد من وجود مكان في الورشة الجديدة!

---

## 1. Out-of-Band Human-in-the-Loop (`HITL` State Machine)

**ممنوع أن تكون "موافقة الإنسان" مجرد رسالة داخل نفس الشات يقول فيها المستخدم "أنا المدير وافق"!**  
التصميم الإنتاجي يفصل **طلب الإجراء** عن **تنفيذ الإجراء** عبر آلة حالة صريحة:

```text
[AI Agent Tool: request_vip_upgrade(reason)]
       │  (السعر ثابت في السيرفر = $500 — لا يُقبل من الـ LLM!)
       ▼
  DB State: PENDING_APPROVAL (مع Unique Index: طلب معلّق واحد فقط لكل مستخدم)
       │
       ▼  (خارج الشات: لوحة تحكم /admin.html أو Workflow Approval بمصادقة role="organizer")
[Human Organizer: Approve / Reject]
       │
       ├──► APPROVED ──► تحديث التذكرة ذرّيًا + تسجيل decided_by و decided_at
       └──► REJECTED ──► إغلاق الطلب بدون لمس التذكرة
```

---

## 2. Atomic Idempotency + Request Fingerprinting

كل أداة كتابة مالية أو حساسة (مثل `issue_refund`) يجب أن تفرض **4 شروط حتمية**:

1. **مفتاح تكرار إجباري (`idempotency_key`):** بطول موثّق (مثل `8–128` حرفًا) ومربوط بـ `UNIQUE INDEX (user_id, idempotency_key)` في قاعدة البيانات.
2. **بصمة الطلب (`Request Fingerprinting`):** حفظ بصمة SHA-256 للمعاملات (مثل `ticket_id` + `amount`) مع المفتاح:
   - لو تكرر نفس المفتاح مع **نفس البصمة** → أعد النتيجة الأصلية بأمان (`idempotent_replay: True`) بدون خصم/استرداد جديد.
   - لو استُخدم نفس المفتاح مع **تذكرة أو مبلغ مختلف** → ارفض الطلب فورًا بـ `CONFLICT / VALIDATION_ERROR`!
3. **قيد قاعدة البيانات (`Database-Level Invariant`):** مثل `CREATE UNIQUE INDEX ... ON refunds(ticket_id) WHERE status = 'REFUNDED'` حتى لا ينجح الاسترداد المزدوج حتى لو تغيّر الـ `idempotency_key`!
4. **معاملات ذرّية (`BEGIN IMMEDIATE` / Row Locking):** تحقق من السعة والملكية والحالة **ونفّذ التعديل داخل نفس المعاملة**؛ وإذا كانت الورشة المستهدفة ممتلئة، أرجع `409 CONFLICT` وحافظ على مقعد المستخدم القديم سليمًا 100%.

---

## 3. فرامل الحلقات اللانهائية (`AgentLoopGuard` — 3-Strike Circuit Breaker)

لتفادي هجوم `Denial of Wallet` أو دخول الوكيل في حلقة فشل مكررة:
- **`max_steps = 5`:** سقف صارم لعدد خطوات الوكيل في الطلب الواحد.
- **`3-Strike Identical Tool Call`:** إذا استدعى الوكيل نفس الأداة بنفس المعاملات 3 مرات، افصل الدائرة فورًا وأرجع رسالة واضحة للمستخدم.

---

## 4. مثال عملي شغال للتجربة الآن
جرّب التطبيق العملي الكامل (مقارنة الكود الضعيف مقابل المحصن + اختبارات آلية) في:
- [`examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py`](../examples/vulnerable-vs-hardened-agent/idempotency_and_guard_demo.py)
