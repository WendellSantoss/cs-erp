# Security Incident Response Plan

## Purpose

Guide the initial response to incidents affecting CS-ERP confidentiality, integrity, or availability. The procedure must be adapted to the infrastructure and responsibilities of each deployment and does not replace legal obligations or specialist assessment.

## 1. Preparation
- Define technical owners and backups.
- Maintain an inventory of applications, databases, integrations, and environments.
- Protect administrative access using least privilege.
- Keep isolated backups and test restoration.
- Define a private communication channel and escalation contacts.

## 2. Identification and recording
- Record detection time and affected environment.
- Preserve original logs and evidence with restricted access.
- Record symptoms, involved services, and observed impact.
- Do not include secrets or personal data in regular tickets.
- Do not delete evidence or restart services without assessing the impact on the investigation.

## 3. Classification

Assess scope, duration, exploitability, affected data, and operational impact. Classify severity and assign an owner to coordinate the response.

## 4. Containment
- Restrict compromised credentials or integrations.
- Isolate affected components when necessary.
- Block unauthorized access without destroying evidence.
- Assess temporary suspension of features.
- Do not perform destructive actions without confirming scope and authorization.

## 5. Eradication and recovery
- Fix the root cause and review related configuration.
- Rotate potentially exposed secrets.
- Restore data only from a validated backup.
- Apply migrations and updates in a controlled manner.
- Run regression, authorization, and integrity tests.
- Monitor the environment after service restoration.

## 6. Communication

Communicate confirmed facts, known impact, actions taken, and next steps. Avoid speculation. Consult legal and privacy owners about any obligations to notify data subjects or authorities.

## 7. Post-incident review
- Prepare a timeline.
- Document the root cause and contributing factors.
- Record corrective actions and owners.
- Create tests that prevent recurrence.
- Update operational procedures.

## Minimum incident record

| Field | Information |
|---|---|
| Identifier | Internal incident code |
| Detected at | Date and time with time zone |
| Environment | Development, staging, or production |
| Affected services | Involved components |
| Severity | Critical, high, medium, or low |
| Owner | Assigned person |
| Confirmed impact | Verified facts |
| Containment | Actions and timestamps |
| Recovery | Validation evidence |
| Follow-up | Open items and deadlines |

Do not perform intrusive tests against third-party systems without authorization. Do not share dumps, tokens, credentials, or personal data in public channels.
