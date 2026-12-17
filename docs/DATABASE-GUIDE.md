# Database Guide

## Technology

PostgreSQL, with SQLAlchemy and versioned migrations managed by Alembic.

## Current domains and tables

| Domain | Tables | Purpose |
|---|---|---|
| Platform | companies, branches, users, roles, user_roles | Organization, branches, and access |
| Audit | audit_logs | Administrative and authentication events |
| Commercial | customers, suppliers | Customer and supplier records |
| Catalog | products | Products, units, and cost/sales prices |
| Inventory | warehouses, stock_movements | Warehouses and movement ledger |

## Guidelines
- Use technical primary keys and business identifiers unique within the company.
- Store dates with time-zone awareness where applicable.
- Use explicit decimal types for monetary values; never use floating point.
- Store inventory quantities with decimal precision.
- Use foreign keys, indexes, and constraints for integrity.
- Include company context in all multi-company operational data.
- Make migrations reversible whenever possible.

## Integrity

Inventory movements and financial entries must not be deleted to correct errors; they must be offset through auditable movements or reversals. Inventory issues are rejected when they exceed the available balance. Movement concurrency, transaction locking, and physical stocktaking will be expanded in later stages.

## Upcoming domains

Purchasing, sales, finance, agriculture, manufacturing, operations, reports, and queryable auditing.
