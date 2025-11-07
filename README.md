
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

