# Security Engineering and Threat Analysis

## 1. Purpose and principles

Define a secure-by-design approach for identity, authorization, multi-company isolation, data protection, APIs, persistence, dependency supply chains, and operations. Each control must be classified according to verifiable evidence in code, configuration, and tests.

Principles: least privilege; deny by default; defense in depth; server-side validation; context isolation; secret protection; traceability; and fail-safe behavior.

## 2. Assets to protect

| Asset | Potential impact |
|---|---|
| Credentials and tokens | Identity compromise |
| Business data | Disclosure, modification, or destruction |
| Financial data | Fraud and inconsistency |
| Inventory movements | Balance distortion |
| Configuration and secrets | System-wide compromise |
| Logs and audit records | Loss of evidence or exposure |
| Database | Unavailability and corruption |
| Pipeline and artifacts | Distribution of compromised code |

## 3. Threat model

The analysis must consider malicious authenticated users, users from different companies, external attackers, compromised credentials, vulnerable dependencies, configuration errors, unauthorized automation, and operational failures. For each threat, document the asset, vector, precondition, impact, likelihood, preventive control, detective control, response, and residual risk.

## 4. Priority attack surfaces

### Authentication

Risks: brute force, credential reuse, stolen tokens, long-lived sessions, and account enumeration. Reference controls: strong password hashing, expiration, error policies that do not reveal whether a user exists, attempt throttling, session revocation, and MFA when approved.

The repository records Argon2id and expiring JWTs. This does not imply that rotating refresh tokens, MFA, effective revocation, or rate limiting are complete. Logout that only removes a token on the client does not, by itself, revoke a token already issued.

### Authorization and IDOR

Risk: identifier manipulation to access records belonging to another user, branch, or company. Controls: resource-level authorization on the server, queries restricted to the authenticated context, relationship validation, and negative cross-access tests.

### Multi-company isolation

Risk: leakage caused by missing filters, inconsistent associations, or trust in client-provided `company_id`. Controls: context derived from identity, mandatory filters, relational constraints, cross-company tests, and CRUD operation reviews.

### Injection and validation

Risk: SQL injection, command execution, filter manipulation, and oversized payloads. Controls: bound parameters, typed validation, allowlists for dynamic sorting, size limits, and rejection of inputs outside the contract.

### Configuration

Risk: default secrets in production, permissive CORS, exposed administrative services, enabled debug mode, or publicly accessible databases. Controls: environment-specific configuration, startup validation, HTTPS, private networking, least privilege, and automated review.

### Dependencies and supply chain

Risk: compromised package, vulnerable version, or untrusted artifact. Controls: declared and reviewed dependencies, periodic updates, vulnerability analysis, lockfiles where applicable, trusted image sources, and minimum CI permissions.

### Logs and auditing

Risk: leakage of tokens, passwords, or personal data; tampering with or unauthorized access to evidence. Controls: redaction, restricted access, defined retention, integrity, and correlation without sensitive content.

## 5. Initial threat matrix

| Threat | Consequence | Control | Evidence |
|---|---|---|---|
| Cross-company access | Data leakage | Server-side scope | Multi-company tests |
| Privilege escalation | Unauthorized action | RBAC and contextual authorization | 401/403 tests |
| Stolen token | Session compromise | Expiration and revocation | Session tests |
| Brute force | Account compromise | Rate limiting | Throttling test |
| Injection | Data disclosure or modification | Bound parameters | Input tests |
| Exposed secret | System compromise | Secret management | Repository scan |
| Migration failure | Unavailability | Backup and rehearsal | Restoration test |
| Vulnerable dependency | Unauthorized execution | Updates and analysis | Dependency report |

## 6. Secure API requirements

Authenticate every private route; authorize each action and resource; validate payload size, type, and structure; apply pagination and limits; do not accept privileged fields without policy; do not return stack traces, SQL, or internal paths; record events without sensitive data; protect repeatable operations against duplication; and apply restrictive CORS according to the environment.

## 7. Secrets, data, and frontend

Secrets must be injected through protected environment variables or a specialized service. Example files must contain placeholders. Real credentials must never enter commits, issues, logs, or screenshots. If exposed, revoke or rotate the secret, identify misuse, and record an incident.

Classify data by sensitivity and purpose. Minimize collection, limit access, define retention, and protect exports. Test environments must use synthetic or anonymized data.

The frontend is not a trust boundary. Hiding buttons does not replace authorization. Avoid rendering untrusted HTML and do not expose secrets through public build variables.

## 8. CI/CD and incident response

Workflows must use minimum permissions, pin third-party actions to trusted versions, avoid secret exposure, and separate validation from publishing. Artifacts must be traceable to a commit.

Response: record the alert and preserve evidence; classify scope and impact; contain the vector; revoke compromised credentials; fix the root cause; recover services and data; notify responsible parties as required; and produce a post-incident analysis.

Review threats when adding an endpoint, module, role, integration, data type, authentication mechanism, or infrastructure change. Residual risk must be accepted by an identified owner.
