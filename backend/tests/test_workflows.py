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
    db.add_all([user, outsider])
    db.commit()
    user_id, company_id = user.id, company.id
    outsider_id, outsider_company_id = outsider.id, other.id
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

        other_client, other_headers = _client_for(outsider_id, outsider_company_id)
        isolated = other_client.get("/api/v1/workflows/compras/requisicoes", headers=other_headers)
        assert isolated.status_code == 200
        assert isolated.json() == []
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
