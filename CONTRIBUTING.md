# Contributing to CS-ERP

Thank you for considering a contribution to CS-ERP. This guide covers the recommended workflow for proposing fixes, features, tests, documentation, and infrastructure improvements.

The project is under active development. Before implementing a change, inspect the current code and open issues. A directory or planning document does not prove that a feature is complete.

## 1. Ways to contribute

You can help by:
- fixing reproducible defects;
- implementing approved features;
- improving automated tests;
- reviewing security and tenant isolation;
- addressing accessibility issues;
- improving documentation and examples;
- identifying performance problems;
- reviewing dependencies and configuration;
- improving development automation;
- reporting issues with enough information to reproduce them.

Small, focused contributions are easier to review and merge.

## 2. Before you start

1. Read the [README](README.md) to understand the project scope and current status.
2. Review [ARCHITECTURE.md](ARCHITECTURE.md) and the documentation for the affected module.
3. Search existing issues and pull requests.
4. Check whether the proposed change aligns with the roadmap.
5. For broad changes, open a discussion issue before implementation.
6. Never use real customer data, credentials, or confidential information in examples.

## 3. Set up the development environment

Check the README and configuration files for the required versions. The project uses Python, Node.js, PostgreSQL, and optional container tooling.

Clone the repository:

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
git switch main
git pull origin main
```

Set up the backend:

```bash
python -m venv .venv
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -e ".[dev]"
```

Set up the frontend:

```bash
cd frontend
npm install
```

Use only scripts declared in `frontend/package.json`.

Create a local environment file from `.env.example`, when available. Use fictional local values and never commit or share your `.env` file.

## 4. Create a branch

Do not develop directly on `main`. Update the base branch and create a focused branch:

```bash
git switch main
git pull origin main
git switch -c feature/short-name
```

Recommended prefixes:

| Prefix | Purpose |
|---|---|
| `feature/` | New functionality |
| `fix/` | Bug fix |
| `docs/` | Documentation |
| `test/` | Tests |
| `refactor/` | Internal restructuring without intentional behavior changes |
| `security/` | Security fix or improvement |
| `accessibility/` | Accessibility improvement |
| `build/` | Dependencies and build configuration |
| `ci/` | Continuous integration |

Use short, lowercase names separated by hyphens.

## 5. Plan the change

Before coding, document the problem, current and expected behavior, affected users and modules, business rules, database and integration impact, security and privacy risks, acceptance criteria, and tests that will demonstrate completion.

Prefer verifiable acceptance criteria. For example: “A user without inventory permission receives an access-denied response when requesting inventory movements” is better than “improve permissions.”

## 6. Code standards

### Backend
- Keep routes, schemas, services, and persistence responsibilities separate.
- Validate all API input.
- Place business rules in the appropriate layer and avoid duplication.
- Use transactions for operations that must be atomic.
- Prefer parameterized queries and ORM facilities.
- Handle errors consistently.
- Never expose stack traces, secrets, or internal details in public responses.
- Enforce authorization on the server for every protected operation.
- Preserve tenant and branch isolation.

### Frontend
- Prefer small, reusable components.
- Separate interface state from domain rules.
- Keep types explicit and avoid unjustified use of `any`.
- Handle loading, error, empty, and success states.
- Provide accessible labels, keyboard navigation, and visible focus.
- Do not treat frontend checks as a substitute for backend authorization.

### Database
- Create schema changes through Alembic migrations.
- Preserve referential integrity and tenant boundaries.
- Use decimal types for monetary values.
- Consider transaction isolation and concurrent updates.
- Never edit an already-applied migration to change production history; add a new migration instead.

## 7. Tests and local validation

Run relevant backend and frontend checks before opening a pull request. Add regression tests for bug fixes and tests for permission boundaries, tenant isolation, validation, and failure cases when applicable.

Do not claim that a test passed unless it was actually executed and its result was checked.

## 8. Pull requests

A pull request should include:
- a concise title and problem statement;
- a summary of the implementation;
- related issue links;
- database migration details, if applicable;
- tests executed and their results;
- screenshots for relevant interface changes;
- known limitations and follow-up work.

Keep the pull request focused. Do not combine unrelated refactors and features.

## 9. Security and privacy

Never commit passwords, API keys, tokens, private certificates, customer records, or production database dumps. Use synthetic data. Report security vulnerabilities through the private GitHub reporting channel when available; do not publish exploitable details in public issues.

## 10. Acceptance criteria

A contribution is ready for review when:
- its behavior and limitations are documented;
- relevant tests are added or updated;
- permissions and tenant isolation are validated;
- no secrets or real personal data are included;
- no known regression is introduced;
- required checks have been executed and their results are reported.

Thank you for helping improve CS-ERP.
