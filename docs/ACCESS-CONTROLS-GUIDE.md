# Access Control and Multi-Company Isolation

## Purpose

Define criteria for implementing and reviewing authorization in CS-ERP. This document is a project reference; it does not claim that every described permission has already been implemented.

## Principles
- Deny by default when explicit permission is absent.
- Authentication identifies the user; authorization determines what the user may do.
- The backend is the final access authority.
- Company scope comes from the authenticated identity and context validated on the server.
- Hiding an action in the frontend never replaces API verification.
- Privileged actions and sensitive changes must be auditable.

## Authorization dimensions

| Dimension | Control question |
|---|---|
| Identity | Who is performing the operation? |
| Company | Which company does the user belong to? |
| Branch | Is the operation limited to authorized branches? |
| Role | Which set of responsibilities has been assigned? |
| Resource | Can the user access this type of data? |
| Action | May the user read, create, update, approve, or delete? |
| Context | Does the current state allow the operation? |

## Reference functional matrix

Roles are illustrative and must be confirmed against business rules.

| Action | Administrator | Domain manager | Operator | Viewer |
|---|---|---|---|---|
| Read authorized data | Yes | Yes | According to module | Yes |
| Create records | Yes | Yes | According to function | No |
| Update records | Yes | According to module | According to function | No |
| Approve operations | According to policy | According to approval limit | No by default | No |
| Manage users | According to policy | No by default | No | No |
| Change settings | Yes | No by default | No | No |
| Read audit records | According to policy | According to scope | No by default | No |

## Endpoint verification
1. Require authentication when the resource is not public.
2. Obtain the company and user from the authenticated context.
3. Validate the role and permission for the action.
4. Query the resource already restricted to the authorized scope.
5. Validate branch, state, and domain rules.
6. Execute changes in a transaction when necessary.
7. Record an audit event for relevant operations.
8. Return errors without revealing data from another scope.

## Isolation tests

Every module containing business data must cover:
- A user from company A reads a resource from company A.
- A user from company A attempts to read a resource from company B.
- A user from company A attempts to update a resource from company B.
- A user without the required role attempts a restricted action.
- A company identifier in the request body does not replace the authenticated context.
- An association with a branch from another company is rejected.

Tests must use fictional companies and users and verify both the HTTP status and the absence of data leakage in the response body.

## Periodic review

Review permissions whenever a role, module, endpoint, integration, or company structure changes. Remove unused permissions and document exceptions with their rationale and owner.
