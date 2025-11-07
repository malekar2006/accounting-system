 HEAD
\
# System Owner Demo — نسخة عرضية

محتوى الحزمة:
- `src/SystemOwnerDemo.jsx` — مكون React يعرض لوحة System Owner (عرضي فقط).
- `sql/migration.sql` — استعلامات SQL لإنشاء الجداول والدور اللازمين (PostgreSQL).
- `node/gen_owner_user.js` — سكربت Node.js لتوليد تجزئة bcrypt لكلمة مرور المالك وطباعة جملة INSERT. **شغّله محليًا وبأمان.**
- `README.md` — هذه الوثيقة.

تعليمات سريعة:
1. لعرض الواجهة التجريبية:
   - يمكنك إدراج `src/SystemOwnerDemo.jsx` كمكون في أي تطبيق React (CRA أو Next.js).
   - هذه النسخة تعمل بدون Backend وتظهر السلوك العرضي فقط.

2. لإنشاء قواعد البيانات والدور والمستخدم (بيئة آمنة):
   - شغّل `sql/migration.sql` على قاعدة PostgreSQL الخاصة بك (تأكد من وجود جداول `users` و `roles` الأساسية).
   - محليًا، شغّل `node/gen_owner_user.js` بعد تثبيت bcrypt:
       npm install bcrypt
       node gen_owner_user.js
   - انسخ INSERT الذي يطبعه السكربت وأدخله في قاعدة البيانات (أو ضمن migration آمن).
   - سجّل الدخول باستخدام الحساب `malek2025` ثم غيّر كلمة المرور وفعل 2FA فورًا.

الأمان:
- لا تخزن كلمة المرور كنص مكشوف في مستودعات عامة.
- فعّل 2FA على حساب المالك واجبر تحققًا إضافيًا قبل تنفيذ أي تغييرات حاسِمة في الإنتاج.
- سجّل كل التغييرات في جدول `audit_logs`.

ملاحظات:
- هذه الحزمة هي نسخة عرضية للعرض التوضيحي فقط — ليست بيئة إنتاجية.


# النظام المحاسبي المتكامل - سفريات وسياحة
Scaffold project for "النظام المحاسبي المتكامل - سفريات وسياحة"

## Overview
- Backend: FastAPI (Python)
- Database: PostgreSQL (Docker)
- Frontend: React (Vite) + Tailwind
- Agent: OpenAI integration endpoint
- Bilingual UI scaffold (Arabic/English) using i18next

## Quick start (development)
1. Copy `.env.example` -> `.env` and set values (DATABASE_URL, OPENAI_API_KEY).
2. Run with Docker Compose:
```bash
docker-compose up --build
```
3. Backend: http://localhost:8000
4. Frontend: http://localhost:3000

## What's included
- Backend endpoints for invoices, journal entries, reports (stubs).
- Agent endpoint to query OpenAI (requires `OPENAI_API_KEY`).
- Docker Compose with postgres, redis, pgadmin, backend, frontend.
- Backup script `scripts/backup_db.sh` using `pg_dump`.

## Notes
- This is a starting scaffold. Extend models, business logic, and reporting queries for full production needs.
- For large-scale / heavy write loads, consider PostgreSQL tuning, partitioning, and using managed services (RDS, Cloud SQL, etc.).
2f9670d (initial commit - render deploy setup)
