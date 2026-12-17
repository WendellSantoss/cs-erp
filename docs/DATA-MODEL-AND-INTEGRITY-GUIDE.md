# Data Model, Persistence, and Transactional Integrity

## 1. Purpose and platform

Establish guidelines for relational modeling, persistence, migrations, transactional consistency, and data governance. The reference persistence stack uses PostgreSQL, SQLAlchemy, and Alembic. The database is the authoritative source for persisted records; domain validations and structural constraints must complement one another.

SQLite in isolated tests does not prove full PostgreSQL compatibility. Types, locks, transaction semantics, and database-specific features must be verified against a PostgreSQL test instance.

## 2. Data domains

| Domain | Data sets | Notes |
|---|---|---|
| Platform | Companies, branches, users, and roles | Identity and scope |
| Audit | Authentication and operation events | Controlled retention |
| Master data | Customers, suppliers, and products | Multi-company master data |
| Inventory | Warehouses and movements | Quantity ledger |
| Finance | Accounts, titles, and entries | Decimals and reversals |
| Purchasing and sales | Orders, items, and states | Cross-domain integration |
| Logistics | Shipments, routes, and events | Traceability |

The inventory must distinguish tables present in migrations from planned entities.

## 3. Keys and relationships

Each entity must have a stable primary key. Technical keys must not carry mutable commercial meaning. Business identifiers must have uniqueness within the correct scope — global, company, or branch — explicitly defined in the model and migration.

Foreign keys must represent valid relationships and define deletion behavior compatible with the lifecycle. Cascading deletion must not be used indiscriminately for financial records, inventory movements, audit events, or historical entities.

## 4. Multi-company isolation

Every operational entity belonging to an organization must have a verifiable company relationship. Company scope derives from the authenticated identity. The API must filter database queries using this context rather than loading records and checking them afterward.

Minimum rules:
- validate the owning company of every related entity;
- prevent associations between records from different companies;
- do not accept arbitrary `company_id` as authorization;
- apply scope to collection and item queries;
- cover reads, creation, updates, and soft deletion;
- test valid identifiers belonging to another organization;
- assess composite constraints to reinforce integrity.

## 5. Types and precision

Monetary values must use NUMERIC/DECIMAL with documented precision and scale, never FLOAT for financial calculations. Rounding rules must be explicit for each operation and currency.

Quantities may require fractional precision. Every value must have a defined unit of measure and controlled conversions.

Timestamps must have explicit time-zone semantics. Accounting dates, due dates, and accounting reference dates are not equivalent to creation timestamps. Text fields must have defined limits, normalization, and validation.

## 6. Inventory movement ledger

Inventory must be modeled as the result of traceable movements. Each movement must record, as applicable, product, warehouse, type, quantity, timestamp, source, responsible party, and company context.

Issues must validate availability within a transaction protected against concurrency. A balance query followed by an uncontrolled write is insufficient. Possible strategies include pessimistic row locking, atomic updates, appropriate isolation, or an equivalent proven mechanism.

Corrections should use compensating movements instead of silently changing history. Inventory, reservation, lot, expiration, and transfer policies must be specified before implementation.

## 7. Financial integrity

Titles, entries, settlements, and reversals must have explicit relationships to their source. Settlement must be idempotent or use an equivalent mechanism to prevent duplication on retries. Reversals must reference original entries and preserve audit history.

The model must distinguish original amount, settled amount, outstanding balance, interest, discounts, fees, and currency when these concepts are part of the approved scope. Initial financial structures do not imply complete fiscal accounting or bank reconciliation.

## 8. Transactions

A transaction must cover all changes required to preserve an invariant. Do not keep transactions open during slow external calls. Patterns such as outbox, idempotency, and compensation should be introduced only when requirements and operational design are defined.

Failures must result in consistent rollback. Integration tests must verify final state and the absence of partial effects.

## 9. Alembic migrations

Every change must update models consistently, generate an explicit migration, review upgrade and downgrade, consider volume and locks, apply to a disposable database, validate constraints and indexes, test compatibility, and document risks.

Destructive migrations require a backup plan, change window, and rollback strategy. Do not edit a migration already applied in shared environments without a formal process.

## 10. Indexes, auditing, and lifecycle

Indexes must match real queries: company filters, foreign keys, states, dates, and ordering. Assess plans with EXPLAIN/EXPLAIN ANALYZE. Avoid unpaginated queries, N+1 queries, in-memory-only filtering, and unbounded exports.

Audit events should answer who performed the operation, when, in which context, and which entity was affected, without duplicating personal data or secrets. Define classification, retention, disposal, anonymization, and access control.

## 11. Backup and restoration

The strategy must specify frequency, retention, encryption, location, owners, and approved RPO and RTO. These objectives must reflect operational impact and infrastructure capacity. Periodic tests must verify integrity, referential consistency, and recovery time.

## 12. Review checklist

- [ ] Entity and purpose documented.
- [ ] Data owner and company scope defined.
- [ ] Keys and relationships reviewed.
- [ ] Uniqueness and nullability justified.
- [ ] Types, precision, and units defined.
- [ ] Indexes based on expected queries.
- [ ] Deletion and retention defined.
- [ ] Migration created and reviewed.
- [ ] Integrity and isolation tests added.
- [ ] Concurrency assessed for critical operations.
- [ ] Backup and rollback considered.
