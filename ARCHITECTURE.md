# CS-ERP Software Architecture

## 1. Purpose and authority

This document establishes the reference architecture: logical decomposition, domain boundaries, responsibilities, execution flow, persistence, security, integration, deployment, and evolution. It must be read together with the code, Alembic migrations, configuration, and tests. In case of divergence, actual behavior is determined by executable artifacts. A planned capability must not be interpreted as an available feature.

## 2. Product context

CS-ERP is designed as an integrated enterprise management platform to centralize master data, administrative processes, operational movements, and management information. The architecture must preserve transactional consistency, multi-company isolation, traceability, and incremental evolution.

## 3. Architectural style

The current direction is a modular monolith, with separate presentation and server applications. The backend uses FastAPI/Python; the frontend uses React, TypeScript, and Vite; the reference persistence layer uses PostgreSQL, SQLAlchemy, and Alembic.

This choice reduces premature operational complexity and keeps operations that require consistency within the same transaction boundary. Microservices should only be considered when there is evidence of a need for independent scaling, fault isolation, autonomous deployment cycles, regulatory constraints, or organizational autonomy. The analysis must account for latency, eventual consistency, idempotency, retries, observability, inter-service security, and operational cost.

## 4. Context view

```mermaid
flowchart TB
 U[Business user] --> B[Browser]
 B --> F[React and TypeScript frontend]
 F -->|HTTPS and JSON| A[FastAPI API]
 A --> S[Application services]
 S --> D[Business domains]
 D --> O[SQLAlchemy]
 O --> DB[(PostgreSQL)]
 A --> L[Logs and audit]
```

The browser is not an authority for identity, company scope, financial state, or inventory balance. The API validates authentication, authorization, integrity, and business rules before performing changes.

## 5. Layers and responsibilities

| Layer | Responsibility | Architectural boundary |
|---|---|---|
| Transport | HTTP, schemas, authentication, and serialization | Do not centralize business rules here |
| Application | Use-case orchestration and transactions | Do not expose infrastructure details |
| Domain | Invariants, states, and policies | Independent from transport |
| Infrastructure | Database, integrations, and configuration | Implement defined contracts |
| Presentation | Pages, components, and navigation | Not an access authority |
| Shared | Security, observability, and utilities | Avoid abstractions without consumers |

Controllers should remain cohesive. Rules such as preventing inventory issues greater than the available balance or associating a branch with an incompatible company must be enforced on the server and covered by tests.

## 6. Domain boundaries

| Domain | Responsibility | Reference integrations |
|---|---|---|
| Platform | Companies, branches, users, and roles | Identity and persistence |
| Master data | Customers, suppliers, and products | Platform |
| Inventory | Warehouses, balances, and movements | Master data |
| Purchasing | Requests, quotations, orders, and receipts | Inventory and finance |
| Sales | Proposals, orders, and customer service | Inventory and finance |
| Finance | Liabilities, settlements, and entries | Master data |
| Logistics | Dispatch, routes, and deliveries | Sales and inventory |
| People | Administrative structure | Platform |
| Reports | Queries and indicators | Read interfaces |
| Integrations | Communication with external providers | Explicit contracts |

The table represents the target organization; the presence of a domain does not prove that its use cases have been implemented.

## 7. Dependency rules

1. A domain must not directly change another domain's private models.
2. Cross-domain queries should use read interfaces or published services.
3. Multi-domain operations must declare the transaction owner and preserved invariants.
4. Dependencies must point to stable contracts and avoid cycles.
5. Internal events must define a name, version, producer, consumers, and retry policy.
6. Queues and messaging should only be introduced when there is a verifiable operational requirement.

## 8. Request flow

```mermaid
sequenceDiagram
 participant C as Client
 participant R as FastAPI route
 participant A as Authorization
 participant S as Service
 participant D as Domain
 participant P as Persistence
 C->>R: HTTP request
 R->>A: Validate identity and scope
 A-->>R: Authenticated context
 R->>S: Invoke use case
 S->>D: Validate invariants
 S->>P: Transactional operation
 P-->>S: Result
 S-->>R: Use-case result
 R-->>C: Serialized response
```

This flow is conceptual and must be verified for each endpoint.

## 9. Persistence and consistency

PostgreSQL is the reference transactional repository. SQLAlchemy maps entities and queries; Alembic controls schema evolution. Structural changes must be delivered through versioned migrations that are reviewed and tested against a database compatible with the target environment.

Requirements:
- coherent foreign keys and uniqueness constraints;
- monetary values stored using decimal types;
- quantities with defined precision and units;
- dates with explicit time-zone semantics;
- explicit transaction boundaries;
- preserved history for financial and inventory movements;
- indexes justified by queries and execution plans.

Reading a balance and then writing it does not guarantee consistency under concurrency. Critical operations must assess locking, transaction isolation, constraints, and atomic updates. Concurrent tests must demonstrate preservation of invariants.

## 10. Multi-company isolation

The company context must derive from the authenticated identity and associations verified on the server. Identifiers sent by the browser are input data, not proof of authorization. Queries must restrict results to the authorized scope before serialization. Negative tests across distinct companies are a regression requirement.

## 11. Frontend

The interface should separate pages, components, HTTP services, types, styles, and shared state. The service layer centralizes HTTP configuration, serialization, and error handling. TypeScript types do not replace backend validation. Loading, failure, empty, success, and permission-denied states must be represented explicitly.

## 12. Security and observability

Security must cover authentication, authorization, isolation, validation, secret protection, error handling, auditing, and dependency updates. Future controls, such as MFA, session revocation, and rate limiting, must not be described as active without evidence.

Structured logs should support correlation and diagnosis without recording passwords, tokens, or unnecessary personal data. Liveness indicates that the process responds; readiness checks whether essential dependencies allow it to serve traffic.

## 13. Testing and deployment

The strategy should include unit, integration, API, interface, end-to-end, security, concurrency, and migration tests. CI proves only the configured commands, not acceptance or production readiness.

Environments must have independent configuration and credentials. Before release, verify migrations, HTTPS, CORS, connectivity, backup, restoration, health checks, and rollback procedures.

## 14. Module completion criteria

A module may only be considered complete when requirements are defined; rules and states are documented; models and migrations are reviewed; endpoints are validated; authorization and isolation are tested; the interface is integrated where applicable; failure handling and observability are adequate; tests have been executed; documentation is updated; and evidence is available.

## 15. Related documents

- [Requirements specification](docs/REQUIREMENTS-SPECIFICATION.md)
- [Data model and integrity](docs/DATA-MODEL-AND-INTEGRITY-GUIDE.md)
- [Security and threats](docs/SECURITY-AND-THREATS-GUIDE.md)
- [Operations and continuity](docs/OPERATIONS-AND-CONTINUITY-GUIDE.md)
- [Quality strategy](docs/QUALITY-STRATEGY.md)
