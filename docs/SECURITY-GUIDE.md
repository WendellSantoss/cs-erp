# Security Guide

## Implemented controls
- Passwords stored using Argon2id.
- Signed JWTs with configurable expiration.
- Active user and company checks on every authenticated request.
- Initial role-based authorization in the backend.
- User and branch scope restricted to the authenticated company.
- Branch association validated within the user's company.
- Auditing of login and creation operations.
- Secret configurable through an environment variable; production rejects the development key.

## Outstanding requirements
- Rotating refresh tokens and effective session revocation.
- MFA, password recovery, and lockout after failed attempts.
- Rate limiting, monitoring, and granular resource permissions.
- Retention, query, and export policy for audit records.
- PostgreSQL integration tests and independent security review.
- Secret management and environment-specific CORS configuration.

## Multi-company isolation

Company scope is derived from the authenticated identity. User and branch routes filter data by the company identifier of the authenticated user. A client-supplied identifier does not replace this context. Tests cover attempts to query users from another company and attempts to force branch creation in a different organization.

## Operations

Never use local values from `.env.example` in production. Generate a strong random key, protect database credentials, and deploy the API only after completing outstanding controls and validating the deployment.
