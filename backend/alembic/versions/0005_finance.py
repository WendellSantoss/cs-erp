"""Criar contas e lançamentos financeiros.

Revision ID: 0005_financeiro
Revises: 0004_modulos_empresariais
"""
from alembic import op
import sqlalchemy as sa

revision = "0005_financeiro"
down_revision = "0004_modulos_empresariais"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "financial_accounts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("company_id", sa.Integer(), sa.ForeignKey("companies.id", ondelete="CASCADE"), nullable=False),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("name", sa.String(120), nullable=False),
        sa.Column("kind", sa.String(20), nullable=False, server_default="corrente"),
        sa.Column("opening_balance", sa.Numeric(16, 2), nullable=False, server_default="0"),
        sa.Column("active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_financial_accounts_company_id", "financial_accounts", ["company_id"])
    op.create_index("ix_financial_accounts_company_active", "financial_accounts", ["company_id", "active"])
    op.create_table(
        "financial_entries",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("company_id", sa.Integer(), sa.ForeignKey("companies.id", ondelete="CASCADE"), nullable=False),
        sa.Column("account_id", sa.Integer(), sa.ForeignKey("financial_accounts.id", ondelete="SET NULL")),
        sa.Column("entry_type", sa.String(12), nullable=False),
        sa.Column("description", sa.String(180), nullable=False),
        sa.Column("category", sa.String(80), nullable=False),
        sa.Column("partner_name", sa.String(180)),
        sa.Column("document_number", sa.String(48)),
        sa.Column("issue_date", sa.Date(), nullable=False),
        sa.Column("due_date", sa.Date(), nullable=False),
        sa.Column("settled_at", sa.Date()),
        sa.Column("amount", sa.Numeric(16, 2), nullable=False),
        sa.Column("status", sa.String(16), nullable=False, server_default="aberto"),
        sa.Column("notes", sa.Text()),
        sa.Column("created_by", sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL")),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("entry_type IN ('pagar', 'receber')", name="ck_financial_entries_type"),
        sa.CheckConstraint("status IN ('aberto', 'pago', 'recebido', 'cancelado')", name="ck_financial_entries_status"),
        sa.CheckConstraint("amount > 0", name="ck_financial_entries_amount_positive"),
    )
    op.create_index("ix_financial_entries_company_id", "financial_entries", ["company_id"])
    op.create_index("ix_financial_entries_account_id", "financial_entries", ["account_id"])
    op.create_index("ix_financial_entries_company_due_status", "financial_entries", ["company_id", "due_date", "status"])


def downgrade() -> None:
    op.drop_table("financial_entries")
    op.drop_table("financial_accounts")
