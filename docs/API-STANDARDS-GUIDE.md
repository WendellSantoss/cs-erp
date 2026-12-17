# API Standards

This document defines conventions for new CS-ERP endpoints. Before changing an existing route, review its consumers and tests.

## Addressing

- Keep routes under `/api/v1`.
- Use plural nouns for collections.
- Use path identifiers for operations on a resource.
- Avoid creating a second route for an operation that is already supported.

## Methods and responses

| Operation | Method | Expected response |
|---|---|---|
| Query collection | GET | 200 |
| Query resource | GET | 200 or 404 |
| Create resource | POST | 201 |
| Replace resource | PUT | 200 |
| Partially update resource | PATCH | 200 |
| Delete resource | DELETE | 204 when no response body is returned |

## Validation and errors

Use Pydantic schemas to validate input. Return consistent HTTP status codes: 400 for invalid requests, 401 for missing authentication, 403 for insufficient permission, 404 for a missing resource, and 409 for state or uniqueness conflicts.

Error responses must not reveal SQL, internal paths, credentials, or infrastructure details.

## Company isolation

Every query and change involving business data must apply the scope of the authenticated user's company. Never trust a freely supplied `company_id` from the client to authorize access.

## Pagination

Large collections must provide limit and offset or an equivalent pagination mechanism. Define maximum limits on the server and use deterministic ordering.
