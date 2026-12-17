# CS-ERP Relational Data Model

## Purpose and scope

Revision `0006_dominio_empresarial` adds relational entities for Purchasing, Sales, Logistics, Agriculture, Manufacturing, Human Resources, Assets, and Administration. It complements — and does not replace — the core tables for companies, branches, users, roles, customers, suppliers, products, warehouses, inventory movements, and finance.

Domain records carry a required `company_id`. Foreign keys connect processes to existing master data. Monetary values and quantities use `NUMERIC` to avoid floating-point imprecision; operational dates use `DATE` or `TIMESTAMP`.

## Entities by domain

| Domain | Tables |
|---|---|
| Purchasing | `purchase_requests`, `purchase_request_items`, `purchase_orders`, `purchase_order_items`, `goods_receipts`, `goods_receipt_items` |
| Sales | `sales_opportunities`, `sales_orders`, `sales_order_items`, `sales_invoices` |
| Logistics | `fleet_vehicles`, `deliveries`, `delivery_items`, `delivery_occurrences` |
| Agriculture | `farm_properties`, `farm_plots`, `crop_seasons`, `field_activities`, `harvests` |
| Manufacturing | `production_orders`, `production_materials`, `quality_inspections` |
| HR | `departments`, `employees`, `employee_contracts`, `trainings`, `employee_trainings` |
| Assets | `assets`, `maintenance_orders`, `asset_movements` |
| Administration | `permissions`, `role_permissions`, `access_requests`, `approvals`, `integration_connections`, `integration_executions` |

## Main relationships

- A purchase request may originate orders; each order has items and may receive partial deliveries recorded as goods receipts.
- A sales opportunity may originate a sales order; the order has items and may be invoiced.
- Deliveries may be associated with orders, vehicles, drivers registered as employees, items, and incidents.
- An agricultural property contains plots; plots receive crop seasons; crop seasons have activities and harvest records.
- Production orders reference products and warehouses; consumed materials and quality inspections are linked to the order.
- Employees may belong to departments, have contracts, and participate in training.
- Assets may be allocated to branches and warehouses; maintenance orders and movements preserve history.
- Existing roles receive permissions; access requests and approvals retain owners and states.
- Integration connections record executions, direction, result, and processed quantity.

## Constraints and integrity

The model includes company-level code uniqueness, foreign keys with explicit deletion policies, and checks for non-negative or positive quantities and values as appropriate. Important historical records use `RESTRICT` or `CASCADE` deliberately to avoid accidental deletion of transactional data.

The application still needs to validate in the service layer that related records have matching `company_id` values during write operations. A simple foreign key guarantees that the referenced record exists, but does not by itself guarantee that it belongs to the same company. This control must remain mandatory in the domain/API layer and may be reinforced in a later review with composite foreign keys.

## Applying the migration

From the repository root, with PostgreSQL available and `DATABASE_URL` pointing to it:

```bash
docker compose up -d database
cd backend
alembic upgrade head
```

Example local development environment variable (replace the password with the value configured in Compose):

```dotenv
DATABASE_URL=postgresql+psycopg://cs_erp:LOCAL_PASSWORD@localhost:5432/cs_erp
```

To list the applied revision:

```bash
alembic current
alembic history
```

## Important functional limitations

Creating tables is not equivalent to implementing every process. The entities provide persistence and relationships; services, endpoints, operation-level authorization policies, transactional validation, inventory/finance integration, dedicated screens, workflow tests, and applicable legal/fiscal rules are still required.

In particular, `sales_invoices` represents an internal billing record and does not issue NF-e/NFS-e. `approvals` stores generic approval requests and does not, by itself, implement a complete workflow engine. Integration secrets must be stored in a vault/protected environment variables; `secret_reference` stores only a reference, never plaintext credentials.

The current revision uses SQLAlchemy objects registered in the model package to create tables. After applying the revision in shared environments, do not retroactively edit these definitions to change the historical schema: all evolution must be delivered through a new Alembic migration.
