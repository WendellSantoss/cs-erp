from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.security import create_access_token, hash_password
from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.modules.business.models import Product, Supplier
from app.modules.platform.models import Company, User

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def test_purchase_request_and_order_are_company_scoped_and_transactional():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    db = TestingSession()
    company = Company(name="Empresa Compradora", slug="empresa-compradora")
    other = Company(name="Outra Empresa", slug="outra-empresa-compras")
    db.add_all([company, other])
    db.flush()
    user = User(company_id=company.id, name="Compras", email="compras@erp.test",
                password_hash=hash_password("Senha-segura-123!"), is_superuser=True)
    outsider = User(company_id=other.id, name="Outro", email="outro-compras@erp.test",
                    password_hash=hash_password("Senha-segura-123!"), is_superuser=True)
    supplier = Supplier(company_id=company.id, code="FOR-01", name="Fornecedor Alfa")
    foreign_supplier = Supplier(company_id=other.id, code="FOR-02", name="Fornecedor Externo")
    product = Product(company_id=company.id, sku="MAT-01", name="Material", unit="UN",
                      sale_price=Decimal("15"), cost_price=Decimal("8"))
    db.add_all([user, outsider, supplier, foreign_supplier, product])
    db.commit()
    user_id, company_id = user.id, company.id
    outsider_id, outsider_company_id = outsider.id, other.id
    supplier_id, foreign_supplier_id, product_id = supplier.id, foreign_supplier.id, product.id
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
    other_headers = {"Authorization": f"Bearer {create_access_token(user_id=outsider_id, company_id=outsider_company_id)}"}
    try:
        created = client.post("/api/v1/purchases/requests", headers=headers, json={
            "number": "REQ-2026-001", "description": "Compra de materiais",
            "requested_at": "2026-12-17", "needed_at": "2026-12-22",
            "items": [{"product_id": product_id, "description": "Material", "quantity": "5", "unit_price": "8.50"}],
        })
        assert created.status_code == 201, created.text
        assert created.json()["status"] == "rascunho"
        assert created.json()["items"][0]["quantity"] == "5.000"

        duplicate = client.post("/api/v1/purchases/requests", headers=headers, json={
            "number": "REQ-2026-001", "description": "Duplicada",
            "items": [{"description": "Material", "quantity": "1"}],
        })
        assert duplicate.status_code == 409

        foreign = client.post("/api/v1/purchases/orders", headers=headers, json={
            "number": "PED-EXT-01", "supplier_id": foreign_supplier_id,
            "items": [{"product_id": product_id, "description": "Material", "quantity": "1", "unit_price": "8"}],
        })
        assert foreign.status_code == 404

        missing_approval = client.post("/api/v1/purchases/orders", headers=headers, json={
            "number": "PED-001", "supplier_id": supplier_id, "request_id": created.json()["id"],
            "items": [{"product_id": product_id, "description": "Material", "quantity": "5", "unit_price": "8.50"}],
        })
        assert missing_approval.status_code == 409

        sent = client.patch(f"/api/v1/purchases/requests/{created.json()['id']}/status",
                            headers=headers, json={"status": "enviada"})
        assert sent.status_code == 200
        approved = client.patch(f"/api/v1/purchases/requests/{created.json()['id']}/status",
                                headers=headers, json={"status": "aprovada"})
        assert approved.status_code == 200
        invalid_transition = client.patch(
            f"/api/v1/purchases/requests/{created.json()['id']}/status",
            headers=headers, json={"status": "enviada"})
        assert invalid_transition.status_code == 409

        order = client.post("/api/v1/purchases/orders", headers=headers, json={
            "number": "PED-001", "supplier_id": supplier_id, "request_id": created.json()["id"],
            "items": [{"product_id": product_id, "description": "Material", "quantity": "5", "unit_price": "8.50"}],
        })
        assert order.status_code == 201, order.text
        assert order.json()["total"] == "42.50"
        assert order.json()["status"] == "rascunho"

        listed = client.get("/api/v1/purchases/orders", headers=headers)
        assert listed.status_code == 200
        assert [row["number"] for row in listed.json()] == ["PED-001"]
        isolated = client.get("/api/v1/purchases/orders", headers=other_headers)
        assert isolated.status_code == 200
        assert isolated.json() == []

        summary = client.get("/api/v1/purchases/summary", headers=headers)
        assert summary.status_code == 200
        assert summary.json()["requisicoes"]["total"] == 1
        assert summary.json()["pedidos"]["total"] == 1
        assert summary.json()["pedidos"]["valor_total"] == "42.50"
        isolated_summary = client.get("/api/v1/purchases/summary", headers=other_headers)
        assert isolated_summary.status_code == 200
        assert isolated_summary.json()["pedidos"]["total"] == 0
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
