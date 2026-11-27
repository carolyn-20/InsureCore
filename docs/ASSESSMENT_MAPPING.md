# Assessment coverage / evidence tracker

| Assessment | Included implementation | Remaining evidence or environment work |
|---|---|---|
| 01 Frontend | Dashboard, product, quote, policy, claims, staff, analytics, admin pages | Record screen demo; accessibility review |
| 02 Backend APIs | Express REST endpoints for core workflows | Complete API integration test suite |
| 03 Database | PostgreSQL schema, constraints and indexes | ERD, migration versioning refinements |
| 04 Access security | JWT and role checks, claim/policy ownership checks | Security test matrix and token revocation |
| 05 Premium engine | FastAPI calculation using Decimal | Expand rule tables/version configuration and benchmarks |
| 06 Claims analytics | FastAPI descriptive aggregates | Add charts, filters, dataset performance tests |
| 07 Workflow | Claim status changes, appeal and settlement checks | Formal transition matrix, assignment SLA/job handling |
| 08 Integrations | Payment settlement mock; evidence metadata mock | Wire sandbox storage, identity, email and SMS services |
| 09 Docker | Compose services, database, Redis, health endpoint | Validate Docker build on host and add worker container |
| 10 Git governance | Docs guidance | Configure protected branches/PR rules on remote repo |
| 11 CI/CD | Basic test scripts | Create workflow, scans, staging and approval gates |
| 12 Testing | API test file and input guards | Full concurrency, E2E and authorization regression suite |
| 13 API docs | API overview | Export OpenAPI and Postman collection |
| 14 Deployment | Compose local deployment | HTTPS, backup/restore, monitoring and deployed evidence |
| 15 Incident simulation | Audit log, validations and idempotency safeguards | Run incident scenarios and capture fix/regression evidence |
