# 🗄️ نمط الإنتاج #3: حماية قواعد البيانات من وكلاء الـ AI (`BigQuery RLS, Safe Views & Cost Caps`)

> **لماذا يتسبب ربط الـ AI بقاعدة البيانات مباشرة في كارثتين؟**  
> 1. **تسريب البيانات (PII & Cross-Tenant Leaks):** الـ LLM يكتب `SELECT *` بكل أريحية، فيسحب إيميلات العملاء، أرقام الهواتف، ملاحظات طبية، أو صفوف تحقيقات احتيال داخلية!  
> 2. **انفجار الفاتورة (`Denial of Wallet`):** استعلام واحد يولّده الموديل بدون `WHERE` على Partition أو بدون `LIMIT` قد يمسح تيرابايت كاملة في ثوانٍ!

---

## 1. المبدأ الهندسي العام (Architecture-First — Database-Enforced Privacy)

**القاعدة الحديدية:** لا تطلب من الـ AI في البرومبت *"أرجوك لا تعرض إيميلات العملاء ولا صفوف الاحتيال"* — **امنع قاعدة البيانات نفسها من إرجاع هذه الصفوف والأعمدة أصلًا!**

1. **Row-Level Security (`RLS`):** سياسة على مستوى الجدول تُفلتر الصفوف المحظورة (مثل `region != 'INTERNAL_FRAUD_REVIEW'` أو `tenant_id = current_tenant`) تلقائيًا قبل أن يرى الوكيل أي نتيجة.
2. **Curated Masked Authorized / Safe Views:**
   - لا تمنح وكيل البيانات صلاحية قراءة الجداول الخام (`shop_raw.*`).
   - أنشئ طبقة Views مقنّعة (`shop_curated.v_orders_safe`, `v_customers_safe`) تخفي الإيميلات (`ma***@example.com`) والأرقام (`***-***-4821`) وتسقط الأعمدة الحساسة تمامًا.
3. **Verified Queries (الاستعلامات الموثّقة):** للأسئلة الحساسة والمالية المتكررة، زوّد الوكيل باستعلامات SQL مراجعة بشريًا ومعتمدة لتفادي أخطاء الـ Joins والهلوسة الإحصائية.
4. **Hard Cost Caps (سقف التكلفة الحتمي):** افرض دائمًا `LIMIT` + فلتر Partition زمني + حد أقصى لحجم البيانات الممسوحة لكل استعلام.

---

## 2. التطبيق العملي على Google Cloud (`BigQuery Data Agents` + `QueryJobConfig`)

### أ. حماية البيانات عبر RLS + Safe Views (من `build-ai-agents-3-ways-prod`)
- وضع الجداول الخام في Dataset معزول (`shop_raw`) وتطبيق `CREATE ROW ACCESS POLICY` لإخفاء السجلات الداخلية (`INTERNAL_FRAUD_REVIEW`).
- ربط **BigQuery Data Agent** فقط بالـ Safe Views داخل `shop_curated` (`v_orders_safe`, `v_customers_safe`).
- تفعيل سقف التكلفة في إعدادات الوكيل: `Maximum bytes billed = 1,000,000,000` (~1 GB). لو حاول أي استعلام محادثي مسح أكثر من 1 GB، يوقفه BigQuery قبل احتساب التكلفة!

### ب. فرض `maximum_bytes_billed` برمجيًا في الكود (Python)
```python
from google.cloud import bigquery


def run_bounded_query(
    client: bigquery.Client,
    project_id: str,
    attendee_id: int,
    max_mb: int = 100,
) -> list[dict[str, object]]:
    """Execute a parameterized, partition-filtered, byte-capped BigQuery query."""
    job_config = bigquery.QueryJobConfig(
        # Hard server-side cap: BigQuery aborts before scanning/billing beyond this limit
        maximum_bytes_billed=max_mb * 1024 * 1024,
        query_parameters=[
            bigquery.ScalarQueryParameter("attendee_id", "INT64", attendee_id),
        ],
    )
    sql = f"""
        SELECT event_id, action, created_at
        FROM `{project_id}.curated.v_event_logs_safe`
        WHERE event_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 7 DAY)
          AND attendee_id = @attendee_id
        ORDER BY created_at DESC
        LIMIT 50
    """
    return [dict(row) for row in client.query(sql, job_config=job_config).result()]
```

---

## 3. مراجع رسمية موثّقة
- [BigQuery Data Agents Documentation](https://docs.cloud.google.com/bigquery/docs/create-data-agents)
- [Use the Managed BigQuery MCP Server](https://docs.cloud.google.com/bigquery/docs/use-bigquery-mcp)
- [BigQuery Row-Level Security Intro](https://cloud.google.com/bigquery/docs/row-level-security-intro)
- [BigQuery Authorized Views](https://cloud.google.com/bigquery/docs/authorized-views)
- [BigQuery Cost Best Practices (`maximum_bytes_billed`)](https://cloud.google.com/bigquery/docs/best-practices-costs)
