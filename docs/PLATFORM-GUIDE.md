# Enterprise Platform and Master Data

## Implemented scope

The platform centralizes identity and organizational boundaries:
- Companies and branches.
- Users linked to a company and, optionally, a branch.
- Initial roles per company.
- JWT authentication with passwords stored using Argon2id.
- Initial auditing of logins and master-data creation.
- Backend company isolation.
- Customer, supplier, product, and warehouse records.
- Inventory movement ledger with receipts, issues, and positive adjustments.

## Initialization

1. Configure `.env` with `DATABASE_URL` and `SECRET_KEY`.
2. Run migrations: `alembic -c backend/alembic.ini upgrade head`.
3. Create the first company and administrator using the command documented in `backend/scripts/create_administrator.py`.
4. Start the API with `uvicorn app.main:app --app-dir backend --reload`.

There is no public registration for companies or administrator users.

## Endpoints

| Method | Route | Access |
|---|---|---|
| POST | `/api/v1/auth/login` | Public |
| GET | `/api/v1/auth/me` | Authenticated |
| POST | `/api/v1/auth/logout` | Authenticated (removes token on the client) |
| GET | `/api/v1/companies/current` | Authenticated |
| GET / POST | `/api/v1/branches` | Authenticated / administrator |
| GET / POST | `/api/v1/users` | Administrator |
| GET / POST | `/api/v1/customers` | Authenticated / administrator or sales |
| GET / POST | `/api/v1/suppliers` | Authenticated / administrator or purchasing |
| GET / POST | `/api/v1/products` | Authenticated / administrator or inventory |
| GET / POST | `/api/v1/warehouses` | Authenticated / administrator or inventory |
| GET | `/api/v1/inventory/stock` | Authenticated |
| GET | `/api/v1/inventory/movements` | Authenticated |
| POST | `/api/v1/inventory/movements` | Administrator or inventory |

## Inventory rules

- Each movement belongs to a company, product, and warehouse.
- Product and warehouse are checked within the authenticated company's scope.
- Quantity must be positive and type must be receipt, issue, or adjustment.
- Issues cannot exceed the available balance.
- Movements are retained as history; the API does not physically delete them.
- Balance is calculated from the movement ledger.

## Controls and limitations

- Company scope is derived from the authenticated identity.
- Passwords are stored using Argon2id; JWTs have an expiration.
- Logout does not yet revoke the token on the server.
- Rotating refresh tokens, MFA, password recovery, rate limiting, granular permissions, and administrative audit queries remain pending.
- Current balance is calculated by querying movements; aggregation/index optimization and concurrency tests are needed before handling large volumes.
- CI uses SQLite. Real PostgreSQL integration still requires dedicated testing.
- Do not use in production before completing hardening and security review.
