# Evolution Roadmap

## Stage 1 — Technical foundation

Modular structure, environment-based configuration, PostgreSQL, Alembic, health endpoint, CI, and architectural documentation.

## Stage 2 — Platform and master data

Companies, branches, users, authentication, roles, permissions, auditing, and multi-company isolation.

## Stage 3 — Core master data

Customers, suppliers, employees, products, categories, and units of measure.

## Stage 4 — Core operations

Inventory and movements; purchasing and receiving; sales and orders.

## Stage 5 — Finance

Accounts payable and receivable, cash, banking, cash flow, and integration with purchasing and sales.

## Stage 6 — Specialized domains

Agriculture, manufacturing, production, operations, assets, and maintenance.

## Stage 7 — Consolidation

Reports, indicators, import/export, load and security testing, observability, backup, and deployment.

Stages will be divided into small, reviewable, documented pull requests.

## Operational layer for enterprise modules

Revision 0004 adds multi-company persistence for specialized records, documents, and notifications. The Operations Center provides an initial interface to query and register master data and documents for purchasing, sales, finance, agriculture, manufacturing, people, assets, operations, and governance. The API records auditing on writes, validates status transitions, provides aggregated indicators, and exports documents as CSV.

**Delivery limitations:** this is a generic operational foundation, not a set of complete specialized modules. Tax and accounting calculations, NF-e issuance, banking integrations, payroll, industrial/agronomic costing, receiving and settlement routines integrated with inventory, granular permissions, and editing/deletion with complete audit trails still need to be developed.
