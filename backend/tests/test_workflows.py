from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.security import create_access_token, hash_password
from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.modules.operations.models import ERPDocument, ERPRecord
from app.modules.business.models import Product, StockMovement, Warehouse
from app.modules.platform.models import Company, User

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def _client_for(user_id: int, company_id: int):
    def override_db():
        session = TestingSession()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_db
    client = TestClient(app)
    headers = {"Authorization": f"Bearer {create_access_token(user_id=user_id, company_id=company_id)}"}
    return client, headers


def test_domain_workflows_create_records_and_documents_with_company_scope():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = TestingSession()
    company = Company(name="Empresa A", slug="empresa-workflow-a")
    other = Company(name="Empresa B", slug="empresa-workflow-b")
    db.add_all([company, other])
    db.flush()
    user = User(company_id=company.id, name="Administrador", email="admin@workflow.test",
                password_hash=hash_password("Senha-segura-123!"), is_superuser=True)
    outsider = User(company_id=other.id, name="Outro administrador", email="outro@workflow.test",
                    password_hash=hash_password("Senha-segura-123!"), is_superuser=True)
    restricted = User(company_id=company.id, name="Usuário sem perfil", email="restrito@workflow.test",
                      password_hash=hash_password("Senha-segura-123!"), is_superuser=False)
    db.add_all([user, outsider, restricted])
    db.commit()
    user_id, company_id = user.id, company.id
    outsider_id, outsider_company_id = outsider.id, other.id
    restricted_id = restricted.id
    db.close()

    client, headers = _client_for(user_id, company_id)
    try:
        requisition = client.post("/api/v1/workflows/compras/requisicoes", headers=headers, json={
            "codigo": "REQ-100", "titulo": "Aquisição de materiais",
            "descricao": "Materiais para operação", "dados": {"centro_custo": "OP-01"},
        })
        assert requisition.status_code == 201, requisition.text
        assert requisition.json()["recurso"] == "record"
        assert requisition.json()["situacao"] == "ativo"

        listed = client.get("/api/v1/workflows/compras/requisicoes", headers=headers)
        assert listed.status_code == 200
        assert [item["codigo"] for item in listed.json()] == ["REQ-100"]

        moved = client.patch("/api/v1/workflows/compras/requisicoes/1/situacao",
                             headers=headers, json={"situacao": "em_andamento"})
        assert moved.status_code == 200, moved.text
        completed = client.patch("/api/v1/workflows/compras/requisicoes/1/situacao",
                                 headers=headers, json={"situacao": "concluido"})
        assert completed.status_code == 200, completed.text
        invalid_transition = client.patch("/api/v1/workflows/compras/requisicoes/1/situacao",
                                          headers=headers, json={"situacao": "ativo"})
        assert invalid_transition.status_code == 409

        quotation = client.post("/api/v1/workflows/compras/cotacoes", headers=headers, json={
            "codigo": "COT-100", "titulo": "Cotação de equipamentos",
            "parceiro": "Fornecedor Alfa", "valor": "1250.00",
            "data_emissao": "2026-12-01", "data_vencimento": "2026-12-15",
            "dados": {"prazo_entrega_dias": 5},
        })
        assert quotation.status_code == 201, quotation.text
        assert quotation.json()["recurso"] == "document"
        assert quotation.json()["valor"] == "1250.00"

        duplicate = client.post("/api/v1/workflows/compras/cotacoes", headers=headers, json={
            "codigo": "COT-100", "titulo": "Cotação duplicada",
        })
        assert duplicate.status_code == 409

        invalid_dates = client.post("/api/v1/workflows/vendas/orcamentos", headers=headers, json={
            "codigo": "ORC-100", "titulo": "Orçamento", "data_emissao": "2026-12-20",
            "data_vencimento": "2026-12-10",
        })
        assert invalid_dates.status_code == 422

        summary = client.get("/api/v1/workflows/indicadores-resumo", headers=headers)
        assert summary.status_code == 200
        assert summary.json()["registros_por_modulo"]["compras"] == 1
        assert summary.json()["documentos_por_modulo_situacao"][0]["valor"] == "1250.00"

        audit_events = client.get("/api/v1/workflows/auditoria?limit=20", headers=headers)
        assert audit_events.status_code == 200
        assert any(event["acao"] == "criar_fluxo" for event in audit_events.json())

        export = client.get("/api/v1/workflows/relatorio-csv/compras", headers=headers)
        assert export.status_code == 200
        assert "COT-100" in export.text
        assert "REQ-100" in export.text

        other_client, other_headers = _client_for(outsider_id, outsider_company_id)
        isolated = other_client.get("/api/v1/workflows/compras/requisicoes", headers=other_headers)
        assert isolated.status_code == 200
        assert isolated.json() == []

        restricted_client, restricted_headers = _client_for(restricted_id, company_id)
        forbidden = restricted_client.post("/api/v1/workflows/pessoas/funcionarios",
                                           headers=restricted_headers, json={
            "codigo": "FUN-001", "titulo": "Funcionário sem permissão",
        })
        assert forbidden.status_code == 403
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)



def test_stock_reservations_and_transfers_preserve_available_balance():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = TestingSession()
    company = Company(name="Empresa Estoque", slug="empresa-estoque-workflow")
    db.add(company)
    db.flush()
    user = User(company_id=company.id, name="Estoque", email="estoque@workflow.test",
                password_hash=hash_password("Senha-segura-123!"), is_superuser=True)
    db.add(user)
    db.flush()
    product = Product(company_id=company.id, sku="SKU-100", name="Componente", unit="UN",
                      sale_price=Decimal("20.00"), cost_price=Decimal("10.00"))
    source = Warehouse(company_id=company.id, code="DEP-A", name="Depósito A")
    target = Warehouse(company_id=company.id, code="DEP-B", name="Depósito B")
    db.add_all([product, source, target])
    db.flush()
    db.add(StockMovement(company_id=company.id, user_id=user.id, product_id=product.id,
                         warehouse_id=source.id, kind="entrada", quantity=Decimal("100.000"),
                         reference="SALDO-INICIAL"))
    db.commit()
    user_id, company_id = user.id, company.id
    product_id, source_id, target_id = product.id, source.id, target.id
    db.close()

    client, headers = _client_for(user_id, company_id)
    try:
        reservation = client.post("/api/v1/workflows/estoque/reservas", headers=headers, json={
            "codigo": "RES-001", "titulo": "Reserva para pedido",
            "dados": {"produto_id": product_id, "deposito_id": source_id, "quantidade": "30"},
        })
        assert reservation.status_code == 201, reservation.text
        reservation_id = reservation.json()["id"]

        balance = client.get("/api/v1/inventory/stock", headers=headers)
        assert balance.status_code == 200
        source_balance = next(row for row in balance.json() if row["warehouse_id"] == source_id)
        assert source_balance["quantity"] == "100.000"
        assert source_balance["reserved_quantity"] == "30"
        assert source_balance["available_quantity"] == "70.000"

        blocked = client.post("/api/v1/inventory/movements", headers=headers, json={
            "product_id": product_id, "warehouse_id": source_id,
            "kind": "saida", "quantity": "80",
        })
        assert blocked.status_code == 409

        transfer = client.post("/api/v1/workflows/estoque/transferencias", headers=headers, json={
            "codigo": "TRF-001", "titulo": "Transferência entre depósitos",
            "dados": {"produto_id": product_id, "deposito_origem_id": source_id,
                      "deposito_destino_id": target_id, "quantidade": "70"},
        })
        assert transfer.status_code == 201, transfer.text
        balances = client.get("/api/v1/inventory/stock", headers=headers).json()
        source_balance = next(row for row in balances if row["warehouse_id"] == source_id)
        target_balance = next(row for row in balances if row["warehouse_id"] == target_id)
        assert source_balance["available_quantity"] == "0.000"
        assert target_balance["quantity"] == "70.000"

        cancelled = client.patch(
            f"/api/v1/workflows/estoque/reservas/{reservation_id}/cancelar", headers=headers
        )
        assert cancelled.status_code == 200
        assert cancelled.json()["situacao"] == "cancelado"
        balances = client.get("/api/v1/inventory/stock", headers=headers).json()
        source_balance = next(row for row in balances if row["warehouse_id"] == source_id)
        assert source_balance["available_quantity"] == "30.000"
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
