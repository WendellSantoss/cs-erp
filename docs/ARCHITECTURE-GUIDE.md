# CS-ERP Architecture Guide

## Architectural style

The system starts as a **modular monolith**. The backend and frontend are separate applications; business domains remain in modules with explicit boundaries. This reduces initial operational complexity and allows modules to evolve independently when a demonstrated need arises.

## High-level view

```mermaid
flowchart TD
    U[User] --> WEB[React frontend]
    WEB --> API[FastAPI API]
    API --> IAM[Identity and permissions]
    API --> DOM[Module layer]
    DOM --> FIN[Finance]
    DOM --> INV[Inventory]
    DOM --> PUR[Purchasing]
    DOM --> SAL[Sales]
    DOM --> AGR[Agriculture]
    DOM --> MFG[Manufacturing]
    DOM --> OPS[Operations]
    DOM --> DB[(PostgreSQL)]
```

## Backend layers
- **API:** HTTP contracts, authentication, authorization, and serialization.
- **Application:** orchestrates use cases and transactions.
- **Domain:** entities, policies, and business rules.
- **Infrastructure:** persistence, integrations, and external services.
- **Shared:** auditing, identifiers, pagination, and utilities.

## Rules
- A module must not directly access another module's internal tables.
- Integrations must use public services or documented internal events.
- The HTTP layer must not contain complex business rules.
- Financial and inventory operations must be transactional and auditable.
- Every query must respect the authorized company and branch.

## Frontend

The interface is organized by features. Each domain has its own screens, components, and types; generic elements belong in `components/`. The backend is the authority for permissions.

## Evolution

Independent services will only be considered when scale, team autonomy, or availability requirements justify the additional cost.
