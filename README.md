<div align="center">

# CS-ERP
### Integrated Enterprise Management Platform

**Modular architecture · Business operations · Multi-company management · Traceability · Software engineering**

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/Frontend-React-61DAFB?logo=react&logoColor=20232A)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/Status-In%20development-orange)](#project-status)

[Overview](#1-overview) · [Architecture](#3-software-architecture) · [Modules](#4-domains-and-modules) · [Installation](#9-installation-and-execution) · [Interface](#7-user-experience-and-animations) · [Quality](#11-quality-and-testing) · [Documentation](#17-technical-documentation)

</div>

---

## 1. Overview

**CS-ERP** is an Enterprise Resource Planning (ERP) platform project designed to centralize information, standardize administrative routines, and support operational processes through a modular structure. Its purpose is to provide an integrated foundation for managing companies, organizational units, users, master records, inventory, purchasing, sales, finance, logistics, operations, and management information.

The solution is organized as a web application with an interface built using React and TypeScript, an HTTP API developed with FastAPI, and a relational persistence layer based on PostgreSQL, SQLAlchemy, and Alembic. The separation between presentation, transport, application, domain, and infrastructure aims to reduce coupling, simplify maintenance, and enable incremental evolution.

The project is under development. Its documentation describes both components already present in the repository and planned capabilities. **The existence of a directory, specification, menu item, or conceptual model does not mean that the corresponding process is fully implemented, integrated, tested, or approved.** Each capability must be assessed based on executable code, API contracts, migrations, and automated evidence.

### Engineering objectives

- Centralize operational data on a platform with explicit domain boundaries.
- Preserve referential integrity and transactional consistency in critical operations.
- Enforce server-side authentication and authorization, with isolation between company contexts.
- Maintain predictable, versionable, and documented API contracts.
- Provide a responsive, accessible, and consistent interface.
- Build audit trails and diagnostic mechanisms for relevant operations.
- Automate quality checks and reduce regression risks.
- Evolve modules through small, verifiable, traceable deliveries.

## 2. Functional scope and operational lifecycle

The following flow represents the reference business lifecycle used to guide architecture and functional evolution. Actual coverage varies by module and must be verified in the code.

```mermaid
flowchart TD
    A[Organizational configuration] --> B[Master data]
    B --> C[Purchasing and sales planning]
    C --> D[Operational execution]
    D --> E[Inventory and logistics movements]
    E --> F[Financial records]
    F --> G[Queries and indicators]
    G --> H[Audit and continuous improvement]
    H -. feedback .-> A
```

### Reference stages

1. **Organizational structure:** companies, branches, users, roles, and settings.
2. **Master data:** customers, suppliers, products, services, units, and warehouses.
3. **Planning:** requests, quotations, orders, forecasts, and activity scheduling.
4. **Execution:** receipts, picking, movements, work orders, and activity records.
5. **Control:** balances, pending items, due dates, incidents, and transaction states.
6. **Analysis:** reports, indicators, and queries filtered by the authorized scope.
7. **Audit:** operation history, authorship, context, integrity, and traceability.

## 3. Software architecture

### 3.1 Architectural style

The adopted architectural direction is a **modular monolith**, with the frontend decoupled from the backend through HTTP contracts. This approach keeps operational complexity under control while domain boundaries are consolidated. Microservices should not be introduced merely because they are a technology trend: they require justification based on independent scaling, fault isolation, deployment autonomy, regulatory requirements, or concrete organizational boundaries.

### 3.2 Logical view

```mermaid
flowchart TB
    U[User] --> WEB[Browser]
    WEB --> FE[React + TypeScript frontend]
    FE -->|HTTPS / JSON| API[FastAPI API]
    API --> AUTH[Authentication and authorization]
    API --> APP[Application services]
    APP --> DOM[Business domains]
    DOM --> ORM[SQLAlchemy]
    ORM --> DB[(PostgreSQL)]
    API --> OBS[Logs and observability]
    DB --> MIG[Alembic - versioned migrations]
```

### 3.3 Layers and responsibilities

| Layer | Technical responsibility | Constraint |
|---|---|---|
| Presentation | Pages, components, navigation, and interface states | Not an authorization authority |
| Transport | HTTP routes, schemas, serialization, and response codes | Avoid complex domain rules |
| Application | Use-case orchestration and transaction boundaries | Do not couple business rules to HTTP details |
| Domain | Invariants, policies, and state transitions | Preserve cohesion and independence |
| Persistence | ORM mapping, queries, and transactions | Respect integrity and scope |
| Infrastructure | Configuration, database, and integrations | Implement explicit contracts |
| Cross-cutting | Security, logs, audit, and observability | Avoid unnecessary abstractions |

### 3.4 Repository structure

```text
cs-erp/
├── .github/                 # Automation, templates, and governance
├── backend/
│   ├── app/
│   │   ├── api/             # Routes, schemas, and HTTP dependencies
│   │   ├── core/            # Configuration and security
│   │   ├── db/              # Sessions and persistence foundation
│   │   ├── modules/         # Business domains and modules
│   │   └── shared/          # Cross-cutting capabilities
│   ├── alembic/             # Migration history
│   ├── scripts/             # Administrative routines
│   └── tests/               # Automated tests
├── frontend/
│   └── src/
│       ├── app/             # Application composition
│       ├── components/      # Shared components
│       ├── features/        # Interface features
│       ├── layouts/         # Visual structures
│       ├── services/        # API communication
│       └── styles/          # Visual system and animations
├── database/                # Data modeling and operations materials
├── docs/                    # Technical specifications
├── deployment/              # Environment and release guidance
├── docker-compose.yml
├── ARCHITECTURE.md
└── README.md
```

This tree describes the repository's reference organization. Some directories may contain documentation or structural placeholders while awaiting implementation.

## 4. Domains and modules

| Domain | Intended functional scope | Main responsibilities |
|---|---|---|
| Platform | Companies, branches, users, and access | Identity, organizational context, and administration |
| Master data | Customers, suppliers, and products | Master records and validation |
| Inventory | Warehouses, balances, and movements | Receipts, issues, adjustments, and stocktaking |
| Purchasing | Requests, quotations, and purchase orders | Procurement, approval, and receiving |
| Sales | Proposals, orders, and customer service | Sales lifecycle and transitions |
| Finance | Accounts, receivables, and settlements | Liabilities, receipts, and payments |
| Logistics | Dispatch, transportation, and delivery | Traceability and incidents |
| People | Employees, teams, and departments | Administrative structure |
| Operations | Work orders, tasks, and assets | Execution and tracking |
| Reports | Queries and indicators | Consolidation and management insights |
| Integrations | External services and connectors | Controlled interoperability |
| Governance | Policies and audit | Controls, evidence, and compliance |

### Domain integration

Communication should take place through application services and explicit contracts. Direct changes to another module's private structures increase coupling and make evolution harder. Composite operations must declare the transaction owner, involved invariants, and failure behavior.

Messaging, queues, and asynchronous processing should be introduced only when supported by demonstrable requirements for volume, decoupling, or fault tolerance. Their adoption requires idempotency, retries, observability, event versioning, and an eventual-consistency strategy.

## 5. Security, identity, and isolation

The API is the trust boundary. The interface may hide unavailable actions, but final authorization must be enforced on the server for every resource and operation.

### Reference controls

- Credential authentication and token validation.
- Contextual authorization and the principle of least privilege.
- Record isolation by company and authorized branch.
- Typed validation of incoming data.
- Secret protection and environment-specific configuration.
- Error handling without exposing internal details.
- Auditing of relevant administrative and transactional operations.
- Review of dependencies and automation permissions.

### Multi-company isolation

Identifiers sent by the browser are input parameters, not proof of authorization. The company context must be derived from the authenticated identity and associations verified by the backend. Queries, relationships, and write operations must respect this scope. Negative tests across organizations are essential to validate this boundary.

### Maturity note

The repository contains authentication mechanisms and platform models, but this must not be interpreted as proof that all advanced controls — such as MFA, refresh-token rotation, centralized session revocation, comprehensive rate limiting, and complete auditing — are implemented. See [SECURITY.md](SECURITY.md) and the [security and threats guide](docs/SECURITY-AND-THREATS-GUIDE.md).

## 6. Data persistence and integrity

The relational layer uses PostgreSQL as its reference database, SQLAlchemy for mapping and data access, and Alembic for schema versioning.

### Guidelines

1. Define primary keys, foreign keys, and uniqueness constraints explicitly.
2. Use decimal types for financial values.
3. Define units and precision for quantities.
4. Distinguish accounting dates, due dates, and audit timestamps.
5. Keep transaction boundaries clear and rollback behavior consistent.
6. Preserve the history of financial and inventory movements.
7. Assess concurrency in operations that change balances.
8. Create indexes based on observed queries and execution plans.
9. Version structural changes through reviewed migrations.
10. Plan retention, backup, and restoration.

### Inventory and financial consistency

Inventory movements must preserve source traceability and must not rely on unprotected read-and-write sequences in concurrent scenarios. Financial settlements must prevent duplicate posting and preserve auditable reversals. Historical changes must not be silently overwritten when a compensating movement is required.

## 7. User experience and animations

The interface uses a corporate visual language with typographic hierarchy, side navigation, information cards, forms, tables, and interaction states. CSS animations complement the experience without replacing textual or semantic feedback.

### Interface animations

- **Content entrance:** subtle opacity and translation transitions for content areas.
- **Cards and indicators:** gentle hover highlighting without excessive movement.
- **Buttons:** color, shadow, and position transitions to indicate interaction.
- **Sidebar:** open and close transitions in the mobile layout.
- **Forms and alerts:** gradual presentation to make state changes noticeable.
- **Tables:** row highlighting and consistent visual scanning.
- **Authentication:** login-screen composition with lightweight animations.

Animations must be short, predictable, and must not block tasks. The operating system's reduced-motion preference must be respected through `prefers-reduced-motion`. Motion must not be the only way to communicate state, error, or success. Accessibility, visible focus, and keyboard navigation remain functional requirements.

## 8. Technologies and tools

| Component | Technology | Purpose |
|---|---|---|
| Backend | Python / FastAPI | API and application services |
| Persistence | PostgreSQL | Relational database |
| ORM | SQLAlchemy | Mapping and queries |
| Migrations | Alembic | Versioned schema evolution |
| Frontend | React | Interface composition |
| Frontend language | TypeScript | Static typing |
| Build and development | Vite | Local server and bundling |
| Icons | Lucide React | Iconography |
| Frontend tests | Vitest | Test execution |
| Containerization | Docker / Compose | Environment standardization |

Actual versions must be checked in `pyproject.toml`, `package.json`, lockfiles, and deployment files.

## 9. Installation and execution

### Prerequisites

- Git.
- Docker Engine and Docker Compose plugin for containerized execution.
- Node.js compatible with the Vite version declared in the project if running the frontend locally.
- Python compatible with the declared dependencies if running the backend locally.
- Access to the PostgreSQL instance used by the environment.

### Clone the repository

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
```

### Configure environment variables

Use `.env.example` as a reference. Create a local configuration without committing real secrets. Review required values in `backend/app/core/config.py` and the Compose configuration before starting the services.

```bash
# Linux / macOS
cp .env.example .env
```

On Windows, copy the file using File Explorer or run:

```powershell
Copy-Item .env.example .env
```

### Run the database and API with Docker Compose

Compose starts PostgreSQL with a persistent volume and, after the database becomes healthy, builds the API. The API startup command automatically applies Alembic migrations before starting the server.

Set a local password in `.env` (do not commit this file):

```dotenv
POSTGRES_PASSWORD=set-a-strong-local-password
SECRET_KEY=generate-a-random-key-with-at-least-32-characters
```

Start the services:

```bash
docker compose up --build -d
```

Follow startup and migration logs:

```bash
docker compose logs -f database api
```

The API is available at `http://localhost:8000`; the OpenAPI documentation is at `http://localhost:8000/docs`. PostgreSQL is published on `localhost:5432`, and data persists in the Docker volume `cs_erp_data`.

Check service status:

```bash
docker compose ps
```

Stop the services without deleting the database:

```bash
docker compose down
```

**Warning:** `docker compose down -v` removes the volume and deletes persisted data. Do not use this option if you want to preserve the database.

### Run the frontend separately

```bash
cd frontend
npm install
npm run dev
```

Production build:

```bash
npm run build
```

Tests:

```bash
npm test
```

### Run the backend separately

Install dependencies according to the groups declared in `pyproject.toml`, configure environment variables, and run the ASGI application according to the project configuration. Example local startup from the `backend` directory, once dependencies are installed:

```bash
uvicorn app.main:app --reload
```

Adjust the command if the ASGI module or local virtual environment differs from the configuration above. Do not run migrations against a shared database without reviewing the target and rollback plan.

## 10. API and HTTP contracts

The API must maintain explicit contracts, input and output schemas, payload validation, consistent HTTP status codes, and stable error messages. FastAPI-generated OpenAPI documentation can support inspection and integration when enabled in the configuration.

### Recommended conventions

- Use HTTP methods according to operation semantics.
- Validate authentication and authorization on every private route.
- Apply pagination, filters, and limits to list endpoints.
- Avoid exposing ORM models directly as public contracts.
- Standardize errors and correlation identifiers.
- Ensure idempotency for operations subject to retries.
- Version breaking contract changes.

## 11. Quality and testing

The quality strategy should cover multiple layers:

| Level | Scope | Examples |
|---|---|---|
| Unit | Isolated rules | Calculations, validators, and transitions |
| Integration | Services and persistence | ORM, transactions, and isolation |
| API | HTTP contracts | Authentication, payloads, and responses |
| Interface | Components and forms | States, navigation, and accessibility |
| End-to-end | Complete journeys | Critical operational workflows |
| Security | Threats and permissions | IDOR, cross-company access, and validation |
| Regression | Fixed defects | Cases that must not fail again |

### Local checks

Frontend:

```bash
cd frontend
npm test
npm run build
```

Backend: consult the development dependencies and test commands defined in `pyproject.toml` and the CI configuration. Run tests against an isolated database compatible with the features being used.

**Do not report a test suite as passing unless it has actually been executed.** A successful build does not prove security, full accessibility, load performance, or production readiness.

## 12. Observability and operations

Operations should provide structured logs, metrics, health checks, dependency diagnostics, backup, restoration, and incident response. Sensitive information — passwords, tokens, keys, and unnecessary personal data — must not be written to logs.

The repository documents health routes, including `/api/v1/health` and `/api/v1/ready`; their actual semantics and checked dependencies must be confirmed in the deployed version's code.

### Continuity

- Define RPO and RTO according to approved criticality.
- Monitor backup failures.
- Perform periodic restoration tests.
- Maintain a deployment rollback procedure.
- Record incidents and corrective actions.
- Validate data integrity after recovery.

## 13. Accessibility, responsiveness, and motion

The interface must maintain semantic structure, labels associated with fields, visible focus, adequate contrast, keyboard operation, and state communication. The layout must adapt to smaller screens without hiding essential information or requiring imprecise gestures.

Animations are supporting features. Content must remain understandable when motion is disabled. Implementation must respect `prefers-reduced-motion`, avoid flashes and abrupt movement, and never make motion a prerequisite for completing a task.

See [ACCESSIBILITY.md](ACCESSIBILITY.md) for detailed criteria.

## 14. Security and vulnerability handling

Do not publish exploitable vulnerability details in public issues. Use the private channel described in [SECURITY.md](SECURITY.md). Exposed secrets must be revoked or rotated, and the source of exposure must be investigated.

Changes to authentication, authorization, multi-company isolation, dependencies, configuration, and persistence require security review proportional to their risk.

## 15. Governance and contributions

Contributions should have a clear scope, rationale, acceptance criteria, relevant tests, and updated documentation. Pull requests should identify affected files, migrations, risks, verification results, and a rollback plan when necessary.

Before starting a broad change:
1. Review issues and the roadmap.
2. Identify the responsible module.
3. Check contracts and dependencies.
4. Describe the expected behavior.
5. Split delivery into reviewable stages.
6. Add tests for positive and negative flows.
7. Update documentation and evidence.

## 16. Project status

CS-ERP is under active development. The interface and API provide initial functionality, while several areas remain under expansion or planning. Do not consider the project production-ready without functional acceptance, security review, integration testing, performance validation, operational configuration, a backup policy, and approval from the responsible stakeholders.

Maturity should be tracked by capability:

- **Implemented:** executable code is present and relevant test evidence exists.
- **Partial:** part of the workflow exists, but known limitations remain.
- **Planned:** a requirement or structure is documented without sufficient implementation.
- **Not assessed:** no recent evidence is available for classification.

## 17. Technical documentation

| Document | Description |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | Architecture, layers, and domain boundaries |
| [docs/README.md](docs/README.md) | Engineering documentation index |
| [Requirements specification](docs/REQUIREMENTS-SPECIFICATION.md) | Functional and non-functional requirements |
| [Data model](docs/DATA-MODEL-AND-INTEGRITY-GUIDE.md) | Persistence and integrity |
| [Security and threats](docs/SECURITY-AND-THREATS-GUIDE.md) | Threat model and mitigation |
| [Quality](docs/QUALITY-STRATEGY.md) | Verification strategy |
| [Operations](docs/OPERATIONS-AND-CONTINUITY-GUIDE.md) | Continuity and observability |
| [Accessibility](ACCESSIBILITY.md) | Inclusive interface requirements |
| [Contributing](CONTRIBUTING.md) | Collaboration process |
| [Governance](GOVERNANCE.md) | Decision-making process |
| [Roadmap](ROADMAP.md) | Planned evolution |
| [Security](SECURITY.md) | Private vulnerability reporting |
| [Support](SUPPORT.md) | Help requests |

## 18. Project links

- **Repository:** https://github.com/WendellSantoss/cs-erp
- **Issues:** https://github.com/WendellSantoss/cs-erp/issues
- **Pull requests:** https://github.com/WendellSantoss/cs-erp/pulls
- **Change history:** [CHANGELOG.md](CHANGELOG.md)
- **Evolution plan:** [ROADMAP.md](ROADMAP.md)

---

<div align="center">

**CS-ERP — Engineering, integration, and enterprise management.**

Documentation evolves alongside the code, requirements, and technical decisions of the project.

</div>
