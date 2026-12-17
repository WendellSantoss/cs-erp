from app.db.base import Base
from app.modules.enterprise.models import ENTERPRISE_TABLES


def test_enterprise_domain_tables_are_registered():
    names = {table.name for table in ENTERPRISE_TABLES}
    assert len(names) == 36
    assert names <= set(Base.metadata.tables)


def test_enterprise_tables_are_tenant_scoped():
    for table in ENTERPRISE_TABLES:
        assert "company_id" in table.c
        assert table.c.company_id.nullable is False
        assert any(fk.target_fullname == "companies.id" for fk in table.c.company_id.foreign_keys)


def test_purchase_and_sales_relations_have_foreign_keys():
    assert "purchase_requests.id" in {fk.target_fullname for fk in Base.metadata.tables["purchase_request_items"].c.request_id.foreign_keys}
    assert "purchase_orders.id" in {fk.target_fullname for fk in Base.metadata.tables["goods_receipts"].c.purchase_order_id.foreign_keys}
    assert "sales_orders.id" in {fk.target_fullname for fk in Base.metadata.tables["sales_invoices"].c.sales_order_id.foreign_keys}
