# CS-ERP Security Policy

## 1. Purpose and commitment

CS-ERP security must be considered throughout the software lifecycle: planning, implementation, review, testing, deployment, and operations. This policy explains how to report vulnerabilities, which components are in scope, how reports are assessed, and which minimum practices must be followed.

> **Maturity status:** CS-ERP remains under active development. The project does not claim to have undergone an independent audit, hold a security certification, or be ready to process real business data in production. Existing controls are partial and require continuous validation.

## 2. How to report a vulnerability

Do not publish exploitable details in public issues, discussions, pull requests, or comments.

Use GitHub's private vulnerability reporting feature, if enabled:
https://github.com/WendellSantoss/cs-erp/security

If the option is unavailable, use a private contact channel published by the maintainer. Do not work around its unavailability by publishing a proof of concept publicly.

### Recommended information

A useful report may include:
- a summary of the issue;
- the affected component, route, or file;
- the observed version, tag, or commit;
- the environment and preconditions;
- potential impact on confidentiality, integrity, and availability;
- minimal steps to reproduce in an environment you own and are authorized to test;
- sanitized evidence;
- a suggested mitigation, if known.

Use fictional data. Remove tokens, passwords, cookies, keys, private addresses, personal data, and customer information before attaching evidence.

## 3. Technical scope

The following vulnerability categories are in scope.

### Application and API
- authentication, authorization, and session management;
- input validation and serialization;
- information disclosure in responses;
- record access controls;
- business logic flaws;
- execution of operations without permission.

### Isolation and persistence
- cross-company or cross-branch access;
- queries that ignore organizational scope;
- referential integrity failures;
- exposure through filters, reports, and exports;
- migrations that compromise data;
- excessive database permissions.

### Interface and integrations
- improper token storage;
- data exposure in the browser;
- insecure API communication;
- inadequate CORS configuration;
- integrations that trust unverified data;
- unsafe error handling.

### Infrastructure and supply chain
- container images;
- deployment files;
- workflows and automation permissions;
- vulnerable dependencies;
- accidental secret exposure;
- network and service configuration.

## 4. Out-of-scope activities

This policy does not authorize:
- testing systems, accounts, or data belonging to third parties;
- aggressive scanning or load testing against shared services;
- social engineering, phishing, or attempted physical access;
- intentional service disruption;
- extraction, modification, or deletion of data;
- exploitation beyond what is necessary to demonstrate the issue;
- production testing without express authorization from the environment owner.

Non-security bugs may be submitted as regular issues, provided they do not expose sensitive data.

## 5. Handling process

The expected process is:

1. **Receipt:** record the report and preserve confidentiality.
2. **Triage:** confirm that the issue relates to the project and that sufficient information is available.
3. **Reproduction:** assess the behavior in an isolated environment using synthetic data.
4. **Analysis:** identify the cause, impact, scope, and preconditions.
5. **Mitigation:** reduce risk while preparing the definitive fix.
6. **Correction:** change the affected code, configuration, or procedure.
7. **Regression:** add tests to prevent recurrence.
8. **Validation:** review the fix and possible side effects.
9. **Communication:** report the resolution and coordinate responsible disclosure.

There is no formal SLA or guaranteed response time at this stage. Priority depends on severity, reproducibility, and maintainer capacity.

## 6. Severity assessment

Classification should consider impact, scope, exploitability, required privileges, and data exposure.

| Category | Conceptual example | Indicative priority |
|---|---|---|
| Critical | Broad and direct compromise of data or administrative control | Immediate containment |
| High | Unauthorized access to business data or privileged actions | Priority fix |
| Medium | Limited exposure or modification with additional conditions | Plan a near-term fix |
| Low | Restricted impact and low abuse potential | Record and prioritize |

This classification is guidance. A specific case may require different handling depending on context.

## 7. Coordinated disclosure

Reporters are asked to:
- allow a reasonable opportunity for analysis and remediation;
- avoid disclosing identifiers, data, or exploitable steps before mitigation;
- avoid testing the issue on third-party systems;
- avoid publishing data obtained during the investigation;
- coordinate any disclosure in advance.

The project does not announce a vulnerability reward program. No payment, recognition, or remediation deadline is promised.

## 8. Expected development security controls

### Identity and authentication
- Store passwords using an appropriate password-hashing algorithm, never in plaintext.
- Define token expiration and validation.
- Avoid logging credentials and tokens.
- Plan session revocation, account recovery, and multi-factor authentication.
- Apply protection against automated authentication attempts.

### Authorization
- Validate permissions on the server for every protected operation.
- Apply least privilege.
- Do not trust identifiers or permissions sent by the browser.
- Test both allowed and denied access paths.
- Review new and existing routes after role-model changes.

### Company isolation
- Derive scope from the authenticated identity.
- Apply scope to queries, updates, deletions, and exports.
- Do not allow a valid identifier to access another company's records.
- Create tests with more than one company and branch.
- Assess background tasks and reports, not only query endpoints.

### Input, output, and errors
- Validate data format, size, and domain.
- Use parameterized queries or an ORM.
- Encode output according to context.
- Do not return stack traces or internal details to clients.
- Limit uploads and validate type and content when file support exists.

### Database and infrastructure
- Use database accounts with least privilege.
- Restrict network access.
- Manage secrets outside the repository.
- Apply migrations in a controlled manner.
- Encrypt traffic in deployed environments.
- Protect backups and test restoration.
- Update dependencies and images after compatibility review.

## 9. Logs, auditing, and privacy

Record enough events to investigate relevant operations without turning logs into a repository of personal data or secrets.

Avoid logging:
- passwords and recovery codes;
- tokens, cookies, and keys;
- complete payment data;
- personal documents without a need;
- full payloads that may contain confidential information.

Define access, retention, integrity, and disposal of records. Audit data is itself protected and must not be accessible indiscriminately.

Real-world use requires assessment of applicable legal and contractual obligations, including Brazil's LGPD where relevant.

## 10. Operator guidance

Before making an instance available:
- generate unique, strong secrets;
- remove demonstration credentials and accounts;
- use HTTPS;
- restrict CORS;
- restrict network and database access;
- configure backups and test restoration;
- update dependencies in a controlled manner;
- define monitoring and alerts;
- configure log retention;
- document owners and incident procedures;
- validate user and service permissions;
- test isolation using distinct accounts and companies.

Do not expose administrative consoles, databases, or internal services directly to the internet without appropriate controls.

## 11. Known limitations and transparency

The current code includes initial controls, including Argon2 password hashing, expiring JWTs, and initial identity, company, and authorization checks. The presence of these mechanisms does not prove complete coverage or remove the need for review.

Areas requiring validation or further work:
- effective token revocation and session management;
- MFA and secure account recovery;
- attempt throttling and protection against abusive automation;
- systematic authorization review across all routes;
- isolation coverage in listings, reports, and tasks;
- auditing, retention, and protection of records;
- PostgreSQL integration and concurrency tests;
- secret management and deployment hardening;
- dependency and image analysis;
- independent review and authorized penetration testing.

Logout and token behavior must be checked in the code and tests for the version in use. Do not assume that discarding a token in the browser revokes a credential already issued by the server.

## 12. Security in contributions

Pull requests that change sensitive areas should explain:
- which assets and data are affected;
- which permissions are required;
- how company scope is enforced;
- which negative scenarios were tested;
- whether configuration or migrations change;
- how the change will be monitored;
- which limitations remain.

Also see [CONTRIBUTING.md](CONTRIBUTING.md), the [security review guide](docs/SECURITY-REVIEW-GUIDE.md), and the [incident response guide](docs/INCIDENT-RESPONSE-GUIDE.md).

## 13. Incidents and response

If an incident is suspected in an instance:
1. preserve evidence without expanding access to data;
2. identify potentially affected systems and accounts;
3. contain compromised access in a controlled manner;
4. preserve relevant logs;
5. rotate exposed credentials;
6. assess data and service integrity;
7. restore operations only after validation;
8. document the cause, impact, and preventive actions.

The environment owner must lead the response, considering applicable legal, contractual, and communication obligations.

## 14. Policy updates

Significant changes to this policy must be recorded in the repository change history. Consult Git history to identify the corresponding version and commit.

---

**Repository:** https://github.com/WendellSantoss/cs-erp  
**Reporting channel:** GitHub Security Advisories / private reporting, if enabled  
**Language:** English
