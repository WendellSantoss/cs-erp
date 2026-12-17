# Security Review Checklist

Use this checklist for changes involving authentication, authorization, business data, or infrastructure.

## Identity and session
- [ ] Passwords are stored only with an appropriate hashing algorithm.
- [ ] Secrets are obtained from environment variables or a secrets manager.
- [ ] Production keys are strong and different across environments.
- [ ] Tokens are validated for signature, expiration, and allowed algorithm.
- [ ] Authentication responses do not reveal whether a specific account exists.

## Authorization and isolation
- [ ] Every protected route requires authentication.
- [ ] Roles are checked on the server.
- [ ] Business queries are filtered by the user's company.
- [ ] Client-provided identifiers cannot access another company's data.
- [ ] Critical operations generate an audit record.

## Data and transport
- [ ] Inputs are validated using schemas.
- [ ] Queries use an ORM or parameters, without unsafe SQL concatenation.
- [ ] CORS contains only required origins.
- [ ] Logs do not include passwords, tokens, or unnecessary personal data.
- [ ] External communication uses TLS in production.

## Delivery
- [ ] Authorization and isolation tests cover both allowed and denied cases.
- [ ] Dependencies are reviewed and updated.
- [ ] Migrations have been reviewed.
- [ ] Production configuration does not use development values.

Checking an item requires verifiable evidence, such as an automated test, reviewed configuration, or documented procedure.
