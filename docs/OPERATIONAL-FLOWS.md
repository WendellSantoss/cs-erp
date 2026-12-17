# Operational Workflow Catalog

This document describes the workflow core exposed by the API. Data is persisted in the existing operational tables (`erp_records` and `erp_documents`), always linked to the authenticated company. Inventory operations also create entries in the movement ledger.

## Endpoints

Prefix: `/api/v1/workflows`

| Method | Route | Purpose |
|---|---|---|
| POST | `/{modulo}/{operacao}` | Create an operational record or document |
| GET | `/{modulo}/{operacao}` | Query a workflow with pagination |
| PATCH | `/{modulo}/{operacao}/{id}/situacao` | Change record status using a validated transition |
| PATCH | `/estoque/reservas/{id}/cancelar` | Cancel an active reservation |
| GET | `/indicadores-resumo` | Consolidate records, documents, and due dates |
| GET | `/auditoria` | Query company audit events (administrator) |
| GET | `/relatorio-csv/{modulo}` | Export records and documents to CSV with formula-injection protection |

All routes require Bearer authentication. Authorization checks the roles assigned to the user and the company scope.

## Operations matrix

| Domain | Operations |
|---|---|
| Purchasing | Requisitions, quotations, orders, and receipts |
| Sales | Quotations, orders, invoices, and returns |
| Inventory | Stocktakes, transfers, reservations, and traceability |
| Logistics | Routes, deliveries, vehicles, and tracking |
| Agriculture | Farms, crop cycles, plots, and field activities |
| Manufacturing | Production orders, materials, and quality inspections |
| People | Employees, teams, and departments |
| Administration | Permissions and settings |

## Creation contract

Example request to create a quotation:

```http
POST /api/v1/workflows/compras/cotacoes
Authorization: Bearer <token>
Content-Type: application/json
```

```json
{
  "codigo": "COT-2026-001",
  "titulo": "Materials quotation",
  "descricao": "Procurement for replenishment",
  "parceiro": "Fornecedor Alfa",
  "valor": "1250.00",
  "data_emissao": "2026-12-01",
  "data_vencimento": "2026-12-15",
  "dados": {
    "prazo_entrega_dias": 5,
    "centro_custo": "OPERACAO"
  }
}
```

The `dados` field allows domain-specific attributes. Essential identifiers, values, and dates are validated by the API. The request keys and route segments above reflect the current API contract and therefore remain unchanged.

## Implemented inventory rules

- Transfers require active products and warehouses belonging to the same company.
- Source and destination warehouses must be different.
- Quantity must be positive.
- A transfer creates two movements in the same commit: an issue from the source and a receipt at the destination.
- An active reservation reduces available balance without changing physical balance.
- Manual issues and transfers check available balance after reservations.
- Cancelling a reservation releases the reserved quantity.
- The balance endpoint returns physical, reserved, and available balances.

To transfer inventory, send the following in `dados`:

```json
{
  "produto_id": 10,
  "deposito_origem_id": 2,
  "deposito_destino_id": 3,
  "quantidade": "12.500"
}
```

To reserve inventory:

```json
{
  "produto_id": 10,
  "deposito_id": 2,
  "quantidade": "4.000"
}
```

## Status and auditing

Operational records may follow the transitions allowed by the API: active to in-progress and completed, with pause, reactivation, or cancellation paths as defined. Invalid transitions return HTTP 409.

Creation, status changes, reservation cancellation, and relevant movements are recorded in the audit trail with user, company, resource, and operation details.

## Analytics and export

The `GET /api/v1/workflows/indicadores-resumo` endpoint returns totals by module, document status, aggregated values, and overdue documents. The API provides consolidated CSV export of records and documents by module through `GET /api/v1/workflows/relatorio-csv/{modulo}`. The workspace also provides document export through `GET /api/v1/workspace/reports/documents.csv?module=<modulo>`.

## Current limitations

The core standardizes persistence, querying, authorization, auditing, and state transitions. Some areas still need specialized entities and rules before they can be considered complete, including tax calculation and fiscal document issuance, quotation and order composition, geographic routing, fleet telemetry, agricultural planning, bills of materials and production reporting, payroll, and role administration with formal approval. JSON additional attributes do not replace these domain models.

## Specialized domain dashboards

The Operations Center presents dedicated dashboards for purchasing, sales, logistics, agriculture, manufacturing, people, assets, and administration. Indicators are calculated from persisted records and documents within the authenticated company's scope, not from demonstration data.

| Domain | Indicators and tracking |
|---|---|
| Purchasing | Requisitions, quotations, orders, receipts, returns, order value, and overdue documents |
| Sales | Quotations, orders, invoices, returns, and recorded revenue |
| Logistics | Routes, deliveries, delivery orders, incidents, and proof of delivery |
| Agriculture | Farms, crop cycles, plots, crops, field activities, applications, and harvests |
| Manufacturing | Production orders, production records, material consumption, and quality controls |
| People | Employees, teams, departments, onboarding, reviews, and training |
| Assets | Assets, equipment, maintenance plans, work orders, inspections, and movements |
| Administration | Roles, registered permissions, policies, integrations, requests, and compliance events |

Distribution bars show the persisted quantity in each category. Monetary metrics are sums of registered documents and do not necessarily represent invoiced, paid, or reconciled values. The administration dashboard queries the existing audit trail and respects administrator authorization.

## Limits when interpreting indicators

Dashboards reflect the level of structure currently available in the operational core. They do not, by themselves, calculate actual quotation-to-order conversion, actual delivery lead time, productivity per hectare, production-line efficiency, absenteeism, depreciation, or asset availability. These indicators require additional domain attributes, events, and business rules. Generic permission records also do not replace an authorization matrix with grant, revocation, and approval workflows.
