"""Create commercial master data and inventory control.

Revision ID: 0003_cadastros_estoque
Revises: 0002_plataforma_acessos
"""
from alembic import op
import sqlalchemy as sa
revision = "0003_cadastros_estoque"
down_revision = "0002_plataforma_acessos"
branch_labels = None
depends_on = None

def upgrade() -> None:
    for table in ("customers", "suppliers"):
        op.create_table(
            table,
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("company_id", sa.Integer(), sa.ForeignKey("companies.id", ondelete="CASCADE"), nullable=False),
            sa.Column("code", sa.String(32), nullable=False),
            sa.Column("name", sa.String(180), nullable=False),
            sa.Column("document", sa.String(24)),
            sa.Column("email", sa.String(255)),
            sa.Column("phone", sa.String(32)),
            sa.Column("city", sa.String(100)),
            sa.Column("state", sa.String(2)),
            sa.Column("active", sa.Boolean(), nullable=False, server_default=sa.true()),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
            sa.UniqueConstraint("company_id", "code", name=f"uq_{table}_company_code"),
        )
        op.create_index(f"ix_{table}_company_id", table, ["company_id"])
        op.create_index(f"ix_{table}_name", table, ["name"])
        op.create_index(f"ix_{table}_document", table, ["document"])
    op.create_table(
        "products",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("company_id", sa.Integer(), sa.ForeignKey("companies.id", ondelete="CASCADE"), nullable=False),
        sa.Column("sku", sa.String(48), nullable=False),
        sa.Column("name", sa.String(180), nullable=False),
        sa.Column("description", sa.Text()),
        sa.Column("unit", sa.String(12), nullable=False, server_default="UN"),
        sa.Column("sale_price", sa.Numeric(14, 2), nullable=False, server_default="0"),
        sa.Column("cost_price", sa.Numeric(14, 2), nullable=False, server_default="0"),
        sa.Column("active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("company_id", "sku", name="uq_products_company_sku"),
        sa.CheckConstraint("sale_price >= 0", name="ck_products_sale_price_nonnegative"),
        sa.CheckConstraint("cost_price >= 0", name="ck_products_cost_price_nonnegative"),
    )
    op.create_index("ix_products_company_id", "products", ["company_id"])
    op.create_index("ix_products_name", "products", ["name"])
    op.create_table(
        "warehouses",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("company_id", sa.Integer(), sa.ForeignKey("companies.id", ondelete="CASCADE"), nullable=False),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("name", sa.String(160), nullable=False),
        sa.Column("location", sa.String(255)),
        sa.Column("active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("company_id", "code", name="uq_warehouses_company_code"),
    )
    op.create_index("ix_warehouses_company_id", "warehouses", ["company_id"])
    op.create_table(
        "stock_movements",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("company_id", sa.Integer(), sa.ForeignKey("companies.id", ondelete="CASCADE"), nullable=False),
        sa.Column("product_id", sa.Integer(), sa.ForeignKey("products.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("warehouse_id", sa.Integer(), sa.ForeignKey("warehouses.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("kind", sa.String(12), nullable=False),
        sa.Column("quantity", sa.Numeric(14, 3), nullable=False),
        sa.Column("reference", sa.String(80)),
        sa.Column("notes", sa.Text()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("kind IN ('entrada', 'saida', 'ajuste')", name="ck_stock_movements_kind"),
        sa.CheckConstraint("quantity > 0", name="ck_stock_movements_quantity_positive"),
    )
    op.create_index("ix_stock_movements_company_id", "stock_movements", ["company_id"])
    op.create_index("ix_stock_movements_product_id", "stock_movements", ["product_id"])
    op.create_index("ix_stock_movements_warehouse_id", "stock_movements", ["warehouse_id"])

def downgrade() -> None:
    for index, table in [
        ("ix_stock_movements_warehouse_id", "stock_movements"),
        ("ix_stock_movements_product_id", "stock_movements"),
        ("ix_stock_movements_company_id", "stock_movements"),
    ]:
        op.drop_index(index, table_name=table)
    op.drop_table("stock_movements")
    op.drop_index("ix_warehouses_company_id", table_name="warehouses")
    op.drop_table("warehouses")
    op.drop_index("ix_products_name", table_name="products")
    op.drop_index("ix_products_company_id", table_name="products")
    op.drop_table("products")
    for table in ("suppliers", "customers"):
        op.drop_index(f"ix_{table}_document", table_name=table)
        op.drop_index(f"ix_{table}_name", table_name=table)
        op.drop_index(f"ix_{table}_company_id", table_name=table)
        op.drop_table(table)
