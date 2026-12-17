# Secure Deployment Checklist

Complete this checklist for each environment. The presence of these items in this document does not mean they have been executed or approved.

## Change preparation
- [ ] Assign a technical owner and approver.
- [ ] Confirm the artifact version, tag, and commit.
- [ ] Review changes and dependencies.
- [ ] Run relevant automated tests.
- [ ] Validate migrations against an isolated database copy.
- [ ] Generate a backup and confirm that restoration is possible.
- [ ] Define a rollback plan and stop conditions.

## Secrets and identity
- [ ] Generate a strong, environment-specific `SECRET_KEY`.
- [ ] Keep secrets outside Git and restrict access.
- [ ] Remove example credentials.
- [ ] Review users, roles, and service accounts.
- [ ] Define a rotation process in case of exposure.
- [ ] Verify that administrative accounts use appropriate authentication.

## Network and application
- [ ] Expose only required ports.
- [ ] Enable HTTPS at the entry point.
- [ ] Restrict CORS to authorized origins.
- [ ] Do not expose the database directly to the internet.
- [ ] Configure request limits at the proxy or gateway.
- [ ] Define security headers at the proxy.
- [ ] Disable debugging tools in production.
- [ ] Review logs to prevent sensitive data exposure.

## Database
- [ ] Create an application user with least privilege.
- [ ] Separate credentials by environment.
- [ ] Validate connectivity and firewall rules.
- [ ] Apply migrations in a controlled manner.
- [ ] Configure automated backups and retention.
- [ ] Perform a test restoration.
- [ ] Monitor storage, connections, and performance.

## Observability and continuity
- [ ] Monitor `/api/v1/health`.
- [ ] Monitor `/api/v1/ready`.
- [ ] Define alerts for errors and outages.
- [ ] Define log retention and protection.
- [ ] Document contacts and escalation.
- [ ] Define RPO and RTO with business owners.
- [ ] Test the recovery procedure.

## Approval

| Field | Record |
|---|---|
| Environment | |
| Version/commit | |
| Technical owner | |
| Date and time | |
| Backup validated | |
| Tests executed | |
| Accepted pending items | |
| Approver | |

**Important:** CS-ERP is currently under development. This checklist does not mean the system is production-ready; outstanding features and risks must be addressed before a real deployment.
