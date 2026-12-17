# Quality and Testing

This document describes CS-ERP automated checks and the commands to run them locally.

## Continuous integration checks

The `.github/workflows/ci.yml` workflow runs two independent jobs:

### Backend

- Sets up Python 3.12.
- Installs development dependencies declared in `pyproject.toml`.
- Checks Python file compilation.
- Starts a disposable PostgreSQL 16 instance for execution.
- Applies all Alembic migrations to the test database.
- Runs the Pytest suite.

### Frontend

- Sets up Node.js 22.
- Installs project dependencies.
- Runs automated tests with Vitest.
- Builds the application with TypeScript and Vite.

## Local execution

From the repository root, install backend dependencies:

```bash
pip install -e ".[dev]"
```

Configure `DATABASE_URL` to point to a development PostgreSQL instance and apply migrations:

```bash
alembic -c backend/alembic.ini upgrade head
pytest -q
```

To validate the frontend:

```bash
cd frontend
npm install
npm test
npm run build
```

## Good practices

1. Create a branch for each fix or improvement.
2. Add tests for new business rules and bug fixes.
3. Do not use real data, credentials, or secrets in tests.
4. Run migrations against a disposable database before proposing schema changes.
5. Update documentation when commands, endpoints, or behavior change.

> Passing continuous integration proves only that the configured automated checks passed. It does not replace acceptance testing, security review, load testing, or validation in a production environment.
