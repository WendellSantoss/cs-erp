"""Add relational tables for the eight enterprise domains.

Revision ID: 0006_dominio_empresarial
Revises: 0005_financeiro

Note: definitions are imported from this revision's model package.
When evolving the schema, create new Alembic revisions; do not modify models
to rewrite database history that has already been applied.
"""
from alembic import op
from app.db.base import Base
from app.modules.enterprise.models import ENTERPRISE_TABLES

revision = "0006_dominio_empresarial"
down_revision = "0005_financeiro"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    names = {table.name for table in ENTERPRISE_TABLES}
    # Ordering respects foreign-key dependencies.
    for table in Base.metadata.sorted_tables:
        if table.name in names:
            table.create(bind=bind, checkfirst=True)
    # Circular manager/department relationship: add it after both tables.
    if bind.dialect.name == "postgresql":
        op.create_foreign_key(
            "fk_departments_manager_employee", "departments", "employees",
            ["manager_id"], ["id"], ondelete="SET NULL"
        )


def downgrade() -> None:
    bind = op.get_bind()
    names = {table.name for table in ENTERPRISE_TABLES}
    if bind.dialect.name == "postgresql":
        op.drop_constraint("fk_departments_manager_employee", "departments", type_="foreignkey")
    # Drop tables in reverse order to preserve dependencies.
    for table in reversed(Base.metadata.sorted_tables):
        if table.name in names:
            table.drop(bind=bind, checkfirst=True)
