# InsureCore

Digital insurance policy, underwriting and claims management platform for the Orion learning assessment. All seed data and external-service integrations are synthetic/demo-only.

## Stack
- Web: Next.js App Router, React, TypeScript
- Business API: Express / Node.js
- Premium calculation: Python + FastAPI + Decimal
- Claims analytics: Python + FastAPI
- Database: PostgreSQL
- Cache/job infrastructure: Redis (included in Compose; job queues not wired in this demo build)
- Containerization: Docker Compose

## Quick start (Docker)
1. Install Docker Desktop and start it.
2. Copy `.env.example` to `.env` and optionally change local credentials.
3. From this folder run:
   ```bash
   docker compose up --build
   ```
4. Open the frontend: http://localhost:3000
5. API health: http://localhost:4000/health
6. Premium service: http://localhost:8001/health
7. Analytics service: http://localhost:8002/health

First start initializes the database schema and demo accounts/products. If you change the schema after the database volume exists, apply migrations manually or recreate the local volume (this removes local data): `docker compose down -v`.

## Demo logins
All accounts use password `Demo1234!`.

| Role | Email |
|---|---|
| Policyholder | customer@insurecore.test |
| Agent | agent@insurecore.test |
| Underwriter | underwriter@insurecore.test |
| Claims officer | claims@insurecore.test |
| Finance officer | finance@insurecore.test |
| Admin | admin@insurecore.test |

## Main workflows
1. Sign in as policyholder.
2. Browse Products → calculate a Quote → Quotes → Issue policy.
3. Policies → request renewal or endorsement.
4. Claims → submit claim against an active policy; evidence is currently metadata-only.
5. Sign in as claims officer/underwriter → Staff Review → update status and approve/reject.
6. Sign in as finance officer/admin → approved claim → simulate settlement. Duplicate settlement attempts are rejected by unique claim/idempotency constraints.
7. Admin → view users and audit records. Analytics shows aggregate synthetic data.

## Local service development
- API: `cd apps/api && npm install && npm start` (requires PostgreSQL and env vars)
- Web: `cd apps/web && npm install && npm run dev`
- Premium: `cd apps/premium && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8001`
- Analytics: `cd apps/analytics && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8002`

## Testing
- API smoke/unit tests: `cd apps/api && npm test`
- Premium calculation: use POST `/calculate` with JSON `{ "insured_value": 100000, "base_rate": 0.018, "deductible": 5000, "risk_factor": 1 }`.
- API integration requires the compose stack to be running. Exercise main workflows in the web UI or use the endpoints in `docs/API.md`.

## Security and demo limitations
- This is an educational demo, not a production insurance product or compliance certification.
- Synthetic accounts/data only. Do not enter real PII, financial credentials, medical information, or documents.
- Demo password hashes are seeded; JWT secret and DB password must be changed before deployment.
- Evidence input stores filenames/notes only. Real file storage and malware scanning are not configured.
- Payment, identity verification, email and SMS integrations are simulated/not connected to third-party providers.
- Redis is provisioned but a durable job queue is not implemented in this version.
- Production hardening (HTTPS/reverse proxy, rate limiting, refresh/revocation, CSRF policy, security scanning, backups/restore drills, monitoring, secret manager, full CI/CD and branch protections) is a deployment exercise.
- The premium formula is a configurable demonstration rule with version label, not an actuarial pricing model.
- Analytics are descriptive only; they do not auto-decide eligibility or claims.

## Assessment mapping
The project contains the UI, REST APIs, PostgreSQL schema, role authorization, premium microservice, analytics microservice, claim state transitions, simulated integrations, Compose stack, basic test files, API reference and incident/security notes. Git governance, fully automated CI/CD, production deployment, real object-storage integration, and comprehensive E2E/security testing require environment-specific completion and evidence; they are not falsely represented as already executed.

## Directory structure
```
apps/web       Next.js frontend
apps/api      Express business API
apps/premium  FastAPI premium calculation
apps/analytics FastAPI claims analytics
infra         PostgreSQL schema
 docs         API reference
```
