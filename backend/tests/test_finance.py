from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.core.security import create_access_token, hash_password
from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.modules.platform.models import Company, Role, User

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def test_financial_workflow_is_scoped_to_company():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = TestingSession()
    company = Company(name="Financeira", slug="financeira")
    other = Company(name="Outra", slug="outra")
    db.add_all([company, other])
    db.flush()
    user = User(company_id=company.id, name="Financeiro", email="financeiro@empresa.com",
                password_hash=hash_password("Senha-segura-123!"))
    role = Role(company_id=company.id, name="financeiro")
    outsider = User(company_id=other.id, name="Outro", email="outro@empresa.com",
                    password_hash=hash_password("Senha-segura-123!"))
    db.add_all([user, role, outsider])
    db.flush()
    user.roles.append(role)
    db.commit()
    user_id, company_id, outsider_id, other_id = user.id, company.id, outsider.id, other.id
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
    outsider_headers = {"Authorization": f"Bearer {create_access_token(user_id=outsider_id, company_id=other_id)}"}
    try:
        account = client.post("/api/v1/finance/accounts", headers=headers,
                              json={"code": "CC-01", "name": "Conta principal", "kind": "corrente", "opening_balance": "1500.00"})
        assert account.status_code == 201, account.text
        payload = {"account_id": account.json()["id"], "entry_type": "receber", "description": "Contrato mensal",
                   "category": "servicos", "partner_name": "Cliente A", "issue_date": "2026-12-01",
                   "due_date": "2026-12-10", "amount": "850.00"}
        entry = client.post("/api/v1/finance/entries", headers=headers, json=payload)
        assert entry.status_code == 201, entry.text
        assert entry.json()["status"] == "aberto"
        detail = client.get(f"/api/v1/finance/entries/{entry.json()['id']}", headers=headers)
        assert detail.status_code == 200
        assert detail.json()["id"] == entry.json()["id"]
        hidden_detail = client.get(f"/api/v1/finance/entries/{entry.json()['id']}", headers=outsider_headers)
        assert hidden_detail.status_code == 404
        assert client.get("/api/v1/finance/entries", headers=outsider_headers).json() == []
        settled = client.post(f"/api/v1/finance/entries/{entry.json()['id']}/settle", headers=headers,
                              json={"settled_at": "2026-12-10"})
        assert settled.status_code == 200
        assert settled.json()["status"] == "recebido"
        summary = client.get("/api/v1/finance/summary", headers=headers).json()
        assert summary["recebido"] == "850.00"
        assert summary["em_aberto"] == 0
        invalid_period = client.get(
            "/api/v1/finance/entries?due_from=2026-12-20&due_to=2026-12-01",
            headers=headers,
        )
        assert invalid_period.status_code == 422
        repeated = client.post(f"/api/v1/finance/entries/{entry.json()['id']}/settle", headers=headers,
                               json={"settled_at": "2026-12-10"})
        assert repeated.status_code == 409

        overdue = client.post(
            "/api/v1/finance/entries",
            headers=headers,
            json={
                "entry_type": "pagar", "description": "Fatura vencida",
                "category": "fornecedores", "issue_date": "2026-12-01",
                "due_date": "2026-12-16", "amount": "125.50",
            },
        )
        upcoming = client.post(
            "/api/v1/finance/entries",
            headers=headers,
            json={
                "entry_type": "receber", "description": "Parcela futura",
                "category": "servicos", "issue_date": "2026-12-01",
                "due_date": "2026-12-24", "amount": "300.00",
            },
        )
        assert overdue.status_code == 201
        assert upcoming.status_code == 201
        aging = client.get("/api/v1/finance/aging?as_of=2026-12-17", headers=headers)
        assert aging.status_code == 200
        buckets = {item["faixa"]: item for item in aging.json()["faixas"]}
        assert buckets["atrasado"]["a_pagar"] == {"quantidade": 1, "valor": "125.50"}
        assert buckets["proximos_7_dias"]["a_receber"] == {"quantidade": 1, "valor": "300.00"}
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
