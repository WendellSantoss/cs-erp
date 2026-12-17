from datetime import date
from decimal import Decimal

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.security import create_access_token, hash_password
from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.modules.operations.models import ERPDocument, ERPNotification, ERPRecord
from app.modules.platform.models import Company, User
from app.api.routes.workspace import MODULES, check

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def test_workspace_accepts_lowercase_module_identifiers():
    assert "ativos" in MODULES
    check("ativos")
    with pytest.raises(HTTPException) as error:
        check("Ativos")
    assert error.value.status_code == 404


def test_dashboard_returns_only_company_data():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = TestingSession()
    company = Company(name="Empresa principal", slug="empresa-principal")
    other = Company(name="Outra empresa", slug="outra-empresa")
    db.add_all([company, other])
    db.flush()
    user = User(company_id=company.id, name="Operador", email="operador@principal.test",
                password_hash=hash_password("Senha-segura-123!"))
    outsider = User(company_id=other.id, name="Outro", email="operador@outra.test",
                    password_hash=hash_password("Senha-segura-123!"))
    db.add_all([user, outsider])
    db.flush()
    db.add_all([
        ERPRecord(company_id=company.id, module="ativos", entity="equipamentos",
                  code="EQ-01", name="Empilhadeira", status="ativo", data={}, created_by=user.id),
        ERPRecord(company_id=other.id, module="ativos", entity="equipamentos",
                  code="EQ-02", name="Trator", status="ativo", data={}, created_by=outsider.id),
        ERPDocument(company_id=company.id, module="financeiro", kind="conta_pagar",
                    number="CP-01", title="Energia", status="rascunho",
                    issue_date=date(2026, 12, 1), due_date=date(2026, 12, 10),
                    total=Decimal("250.00"), data={}, created_by=user.id),
        ERPNotification(company_id=company.id, user_id=user.id, title="Aviso",
                        message="A pending item exists", severity="info", read=False),
        ERPNotification(company_id=other.id, user_id=outsider.id, title="Outro aviso",
                        message="Must not be displayed", severity="info", read=False),
    ])
    db.commit()
    user_id, company_id = user.id, company.id
    db.close()

    def override_db():
        session = TestingSession()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_db
    client = TestClient(app)
    headers = {"Authorization": f"Bearer {create_access_token(user_id=user_id, company_id=company_id)}"}
    try:
        response = client.get("/api/v1/workspace/dashboard", headers=headers)
        assert response.status_code == 200, response.text
        payload = response.json()
        assert payload["cadastros_por_modulo"] == {"ativos": 1}
        assert payload["documentos"] == [{
            "modulo": "financeiro", "status": "rascunho",
            "quantidade": 1, "valor_total": "250.00"
        }]
        assert payload["notificacoes_nao_lidas"] == 1
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)



def test_workspace_lists_support_filters_and_pagination():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = TestingSession()
    company = Company(name="Empresa de testes", slug="empresa-testes")
    db.add(company)
    db.flush()
    user = User(company_id=company.id, name="Consulta", email="consulta@testes.local",
                password_hash=hash_password("Senha-segura-123!"))
    db.add(user)
    db.flush()
    db.add_all([
        ERPRecord(company_id=company.id, module="compras", entity="requisicoes",
                  code="REQ-001", name="Compra de papel", status="ativo", data={}, created_by=user.id),
        ERPRecord(company_id=company.id, module="compras", entity="requisicoes",
                  code="REQ-002", name="Compra de toner", status="pendente", data={}, created_by=user.id),
        ERPRecord(company_id=company.id, module="compras", entity="fornecedores",
                  code="FOR-001", name="Papelaria Central", status="ativo", data={}, created_by=user.id),
        ERPDocument(company_id=company.id, module="compras", kind="pedido_compra",
                    number="PC-001", title="Papel A4", partner_name="Papelaria Central",
                    status="pendente", total=Decimal("120.00"), data={}, created_by=user.id),
        ERPDocument(company_id=company.id, module="compras", kind="cotacao",
                    number="COT-001", title="Toner preto", partner_name="Suprimentos Ltda",
                    status="rascunho", total=Decimal("300.00"), data={}, created_by=user.id),
    ])
    db.commit()
    user_id, company_id = user.id, company.id
    db.close()

    def override_db():
        session = TestingSession()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_db
    client = TestClient(app)
    headers = {"Authorization": f"Bearer {create_access_token(user_id=user_id, company_id=company_id)}"}
    try:
        records = client.get(
            "/api/v1/workspace/records?module=compras&entity=requisicoes&search=papel&limit=1",
            headers=headers,
        )
        assert records.status_code == 200, records.text
        assert len(records.json()) == 1
        assert records.json()[0]["code"] == "REQ-001"

        documents = client.get(
            "/api/v1/workspace/documents?module=compras&status=pendente&kind=pedido_compra&search=papel",
            headers=headers,
        )
        assert documents.status_code == 200, documents.text
        assert len(documents.json()) == 1
        assert documents.json()[0]["number"] == "PC-001"

        invalid_period = client.get(
            "/api/v1/workspace/documents?module=compras&due_from=2026-12-20&due_to=2026-12-01",
            headers=headers,
        )
        assert invalid_period.status_code == 422
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)


def test_notifications_are_scoped_and_can_be_marked_as_read():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = TestingSession()
    company = Company(name="Notifications company", slug="notifications-company")
    other_company = Company(name="Empresa externa", slug="empresa-externa")
    db.add_all([company, other_company])
    db.flush()
    user = User(company_id=company.id, name="User A", email="a@notificacoes.test",
                password_hash=hash_password("Senha-segura-123!"))
    coworker = User(company_id=company.id, name="User B", email="b@notificacoes.test",
                    password_hash=hash_password("Senha-segura-123!"))
    outsider = User(company_id=other_company.id, name="External user", email="fora@notificacoes.test",
                    password_hash=hash_password("Senha-segura-123!"))
    db.add_all([user, coworker, outsider])
    db.flush()
    db.add_all([
        ERPNotification(company_id=company.id, user_id=user.id, title="Minha tarefa",
                        message="Action required", severity="warning", read=False),
        ERPNotification(company_id=company.id, user_id=coworker.id, title="Tarefa de colega",
                        message="Must not be displayed", severity="info", read=False),
        ERPNotification(company_id=company.id, user_id=None, title="Aviso geral",
                        message="Aviso para a empresa", severity="info", read=False),
        ERPNotification(company_id=other_company.id, user_id=outsider.id, title="Aviso externo",
                        message="Must not be displayed", severity="info", read=False),
    ])
    db.commit()
    user_id, company_id = user.id, company.id
    db.close()

    def override_db():
        session = TestingSession()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_db
    client = TestClient(app)
    headers = {"Authorization": f"Bearer {create_access_token(user_id=user_id, company_id=company_id)}"}
    try:
        response = client.get("/api/v1/workspace/notifications?unread_only=true", headers=headers)
        assert response.status_code == 200, response.text
        items = response.json()
        assert {item["title"] for item in items} == {"Minha tarefa", "Aviso geral"}

        notification_id = next(item["id"] for item in items if item["title"] == "Minha tarefa")
        marked = client.patch(f"/api/v1/workspace/notifications/{notification_id}/read", headers=headers)
        assert marked.status_code == 200, marked.text
        assert marked.json()["read"] is True

        read_all = client.post("/api/v1/workspace/notifications/read-all", headers=headers)
        assert read_all.status_code == 200, read_all.text
        assert read_all.json() == {"atualizadas": 1, "nao_lidas": 0}

        remaining = client.get("/api/v1/workspace/notifications?unread_only=true", headers=headers)
        assert remaining.status_code == 200, remaining.text
        assert remaining.json() == []
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
