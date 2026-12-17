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

def preparar():
    Base.metadata.create_all(engine)
    db = TestingSession()
    empresa_a = Company(name="Empresa A", slug="empresa-a")
    empresa_b = Company(name="Empresa B", slug="empresa-b")
    db.add_all([empresa_a, empresa_b])
    db.flush()
    admin = User(company_id=empresa_a.id, name="Admin A", email="admin@empresa-a.com",
                 password_hash=hash_password("Senha-segura-123!"))
    member = User(company_id=empresa_b.id, name="Pessoa B", email="pessoa@empresa-b.com",
                  password_hash=hash_password("Senha-segura-123!"))
    role = Role(company_id=empresa_a.id, name="administrador")
    db.add_all([admin, member, role])
    db.flush()
    admin.roles.append(role)
    db.commit()
    ids = (admin.id, empresa_a.id, member.id, empresa_b.id)
    db.close()
    return ids

def test_company_scope_and_role_protection():
    Base.metadata.drop_all(engine)
    admin_id, company_a, member_id, company_b = preparar()
    def override_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()
    app.dependency_overrides[get_db] = override_db
    client = TestClient(app)
    try:
        token_a = create_access_token(user_id=admin_id, company_id=company_a)
        token_b = create_access_token(user_id=member_id, company_id=company_b)
        response = client.get("/api/v1/companies/current", headers={"Authorization": f"Bearer {token_a}"})
        assert response.status_code == 200
        assert response.json()["id"] == company_a
        users = client.get("/api/v1/users", headers={"Authorization": f"Bearer {token_a}"})
        assert users.status_code == 200
        assert all(item["company_id"] == company_a for item in users.json())
        denied = client.get("/api/v1/users", headers={"Authorization": f"Bearer {token_b}"})
        assert denied.status_code == 403
        cross_company_branch = client.post("/api/v1/branches",
            headers={"Authorization": f"Bearer {token_a}"},
            json={"name":"Unidade externa","code":"EXT","city":None,"state":None,"company_id":company_b})
        assert cross_company_branch.status_code == 201
        assert cross_company_branch.json()["company_id"] == company_a

        customer = client.post("/api/v1/customers",
            headers={"Authorization": f"Bearer {token_a}"},
            json={"code":"CLI-001","name":"Cliente de teste","document":None,"email":None,"phone":None,"city":"Maceió","state":"AL"})
        assert customer.status_code == 201
        product = client.post("/api/v1/products",
            headers={"Authorization": f"Bearer {token_a}"},
            json={"sku":"PROD-001","name":"Produto de teste","unit":"UN","sale_price":"25.00","cost_price":"12.00"})
        assert product.status_code == 201
        warehouse = client.post("/api/v1/warehouses",
            headers={"Authorization": f"Bearer {token_a}"},
            json={"code":"DEP-01","name":"Depósito principal"})
        assert warehouse.status_code == 201
        movement = {"product_id":product.json()["id"],"warehouse_id":warehouse.json()["id"],
                    "kind":"entrada","quantity":"10.000","reference":"IN-001"}
        assert client.post("/api/v1/inventory/movements",
            headers={"Authorization": f"Bearer {token_a}"},json=movement).status_code == 201
        movement["kind"] = "saida"
        movement["quantity"] = "4.000"
        assert client.post("/api/v1/inventory/movements",
            headers={"Authorization": f"Bearer {token_a}"},json=movement).status_code == 201
        balance = client.get("/api/v1/inventory/stock",
            headers={"Authorization": f"Bearer {token_a}"})
        assert balance.status_code == 200
        assert balance.json()[0]["quantity"] == "6.000"
        movement["quantity"] = "7.000"
        insufficient = client.post("/api/v1/inventory/movements",
            headers={"Authorization": f"Bearer {token_a}"},json=movement)
        assert insufficient.status_code == 409
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
