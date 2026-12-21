# 🧠 RPI_PROMPTS.md — برومبتات منهجية `Research → Plan → Implement`

> **المشكلة التي نعالجها (`Context Rot`):** كلما طالت المحادثة مع الـ AI واختلط فيها الاستكشاف بالتعديل بالأخطاء القديمة، يبدأ الموديل في النسيان والهلوسة وتدمير كود كان يعمل.
>
> **الحل الهندسي (`RPI`):** افصل العمل إلى **3 جلسات نظيفة ومستقلة** — كل مرحلة تُنتج ملف Markdown مضغوطًا ومنقّى يُسلَّم للمرحلة التالية، فتبقى نافذة السياق (Context Window) حادة بنسبة 100%.
>
> *جزء من [`arabic-agentic-ai-playbook`](https://github.com/bdiaa248/arabic-agentic-ai-playbook) — عبدالرحمن ضياء (`@DiaaShousha`)*

---

## 🔍 المرحلة 1: `Research` (فهم الكود الحالي بدون لمس أي ملف)

**متى تستخدمها؟** في بداية أي ميزة أو تصليح Bug في مشروع قائم.  
**القاعدة:** ممنوع تمامًا تعديل أي كود في هذه المرحلة.

```text
You are a Staff Software Engineer performing a read-only codebase research pass.
STRICT RULE: Do NOT modify any files or write implementation code yet.

Goal: Understand everything relevant to implementing [اسم الميزة أو العطل] defined in `SPEC.md`.

Tasks:
1. Locate all files, functions, schemas, routes, and tests touched by this domain.
2. Trace the exact current data flow from entry point to database/output (cite exact file paths and line numbers).
3. Identify existing patterns, naming conventions, auth helpers, and error-handling conventions we MUST follow.
4. Surface hidden risks: race conditions, missing auth checks, N+1 queries, hardcoded limits, or breaking API changes.

Output: Write a concise, factual report to `docs/work/RESEARCH.md` (max 150 lines) with exact file paths, symbol names, and open architectural questions.
```

> **بوابة المراجعة البشرية #1:** اقرأ `RESEARCH.md` بنفسك (دقيقتين). لو الـ AI فهم ملفًا غلط، صحّحه الآن قبل التخطيط — تصحيح جملة في `RESEARCH.md` أوفر 100 مرة من تصحيح 400 سطر كود!

---

## 📐 المرحلة 2: `Plan` (تصميم معماري صريح ومقارنة 3 طرق)

**متى تستخدمها؟** في **محادثة جديدة نظيفة (Fresh Chat)** تُغذّى فقط بـ `SPEC.md` + `docs/work/RESEARCH.md` + `AGENTS.md`.

```text
You are a Principal Software Architect designing an implementation plan.
STRICT RULE: Do NOT edit application source code yet.

Context inputs: `AGENTS.md`, `SPEC.md`, and `docs/work/RESEARCH.md`.

Tasks:
1. Exploration Mode: Propose 3 distinct architectural approaches to implement this feature (e.g., Simple, Balanced Production, Heavy Scale). Compare them briefly across complexity, security, latency, and maintainability, then recommend ONE best fit for our current scale.
2. Once I confirm the approach (or using the clearly dominant option if unambiguous), write a step-by-step `docs/work/PLAN.md` containing:
   - Exact files to create/modify and exact function signatures/types.
   - Deterministic security/validation/idempotency rules (NO reliance on LLM prompt alone).
   - Exact automated tests to write (happy path + security/negative + edge cases).
   - Verification commands (`typecheck`, `lint`, `unittest`/`pytest`) that must pass with 0 errors.

Wait for my explicit approval before writing any code.
```

> **بوابة المراجعة البشرية #2:** تأكد إنك **فاهم الخطة بالكامل** وموافق على القرار المعماري (قاعدة Senior #2: *الـ AI يعرض الخيارات وأنت اللي بتختار*).

---

## 🛠️ المرحلة 3: `Implement & Verify` (تنفيذ جراحي مضبوط بالاختبارات)

**متى تستخدمها؟** في **محادثة جديدة نظيفة (Fresh Chat)** تُغذّى فقط بـ `AGENTS.md` + `SPEC.md` + `docs/work/PLAN.md`.

```text
You are a Senior Engineer executing the approved `docs/work/PLAN.md`.

Rules:
1. Follow `AGENTS.md` and `docs/work/PLAN.md` strictly. Do NOT invent out-of-scope refactors or silently skip edge cases.
2. Zero placeholders (`TODO`, `pass`, `...`), zero `any` / `@ts-ignore`, zero silent `except Exception: pass`.
3. Implement in small atomic steps: write the core module, write the unit + negative security tests, then run all verification commands.
4. If any test or typecheck fails, find the root cause (never apply band-aid suppression) and fix it before continuing.
5. At the end, report:
   - Files changed (with brief summary of each).
   - Exact command outputs for typecheck + tests (pass/fail counts).
   - Any remaining edge cases or follow-ups for my manual code review.
```

---

## 🧹 قاعدة إنعاش السياق (Anti-Context-Rot Checklist)

- [ ] **قاعدة الـ 40%:** إذا تجاوزت المحادثة 40–50% من نافذة السياق أو تكررت أخطاء الـ AI مرتين، **أوقف المحادثة فورًا**، لخّص الحالة في `PLAN.md`، وافتح محادثة جديدة نظيفة.
- [ ] **لا تخلط المهام:** ميزة واحدة = دورة RPI واحدة.
- [ ] **لا تضغط `Accept All` أعمى:** اقرأ الـ `git diff` سطرًا بسطر؛ أي سطر في الـ **Security أو الـ Core Logic** لا تستطيع شرحه بصوتك = ممنوع اعتماده!
