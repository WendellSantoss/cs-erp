"""Adicionar as tabelas relacionais dos oito domínios empresariais.

Revision ID: 0006_dominio_empresarial
Revises: 0005_financeiro

Nota: as definições são importadas do pacote de modelos desta revisão.
Ao evoluir o esquema, criar novas revisões Alembic; não alterar os modelos
para tentar reescrever o histórico de banco já aplicado.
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
    # A ordenação respeita as dependências de chaves estrangeiras.
    for table in Base.metadata.sorted_tables:
        if table.name in names:
            table.create(bind=bind, checkfirst=True)
    # Vínculo circular gerente/departamento: adiciona após ambas as tabelas.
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
    # Remoção em ordem inversa para preservar as dependências.
    for table in reversed(Base.metadata.sorted_tables):
        if table.name in names:
            table.drop(bind=bind, checkfirst=True)
