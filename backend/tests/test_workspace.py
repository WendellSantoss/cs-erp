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
                        message="Existe uma pendência", severity="info", read=False),
        ERPNotification(company_id=other.id, user_id=outsider.id, title="Outro aviso",
                        message="Não deve aparecer", severity="info", read=False),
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
