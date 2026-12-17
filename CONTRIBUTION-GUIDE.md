# Contribution Guide

## Language
Use English for pull request and issue titles and descriptions, documentation, and commit messages whenever possible. Code identifiers must follow consistent technical conventions.

## Workflow
1. Update your branch from `main`.
2. Create a branch using one of these prefixes: `feature/`, `fix/`, `docs/`, `test/`, or `refactor/`.
3. Implement a small, cohesive change.
4. Add or update tests.
5. Run the relevant tests and local checks.
6. Open a pull request in English, describing the context, solution, tests, and limitations.
7. Do not merge without review and approval.

## Repository organization
- Backend: domain modules under `backend/app/modules/`.
- Frontend: features under `frontend/src/features/`.
- Technical documentation under `docs/`.
- Database migrations must be managed exclusively through Alembic.

## Commit messages
- `feat(finance): add accounts payable`
- `fix(inventory): prevent negative stock balances`
- `test(sales): cover order cancellation`
- `docs(architecture): update module overview`

## Acceptance criteria
- The feature is documented.
- Relevant tests pass.
- Permissions and company-level isolation are validated.
- No secrets, credentials, or real personal data are included.
- No regressions are introduced.
