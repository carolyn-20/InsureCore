# InsureCore API overview

Base URL: `http://localhost:4000/api`

Authentication: use `POST /auth/login`, then send `Authorization: Bearer <token>`.

## Auth
- `POST /auth/login` — `{email,password}`
- `GET /auth/demo-users` — demo credentials list

## Products
- `GET /products`
- `POST /products` (admin)

## Quotes and policies
- `POST /quotes` — `{product_id,insured_value,deductible,details?}`
- `GET /quotes`
- `POST /quotes/:id/issue`
- `GET /policies`
- `GET /policies/:id`
- `POST /policies/:id/renew`
- `POST /policies/:id/endorsements` — `{change:{...}}`

## Claims
- `POST /claims` — `{policy_id,description,requested_amount,evidence?}`
- `GET /claims`
- `GET /claims/:id`
- `PATCH /claims/:id/status` — `{status,approved_amount?,assigned_to?}`
- `POST /claims/:id/appeals` — `{reason}`
- `POST /claims/:id/settlement` — `{amount?,idempotency_key?}`

## Analytics and admin
- `GET /analytics/summary`
- `GET /admin/users`
- `GET /admin/audit`
- `GET /admin/endorsements`
- `GET /admin/renewals`

Health checks: API `/health`, premium service `/health`, analytics service `/health`.
