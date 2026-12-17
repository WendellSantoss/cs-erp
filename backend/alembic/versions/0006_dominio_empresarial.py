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


def downgrade() -> None:
    bind = op.get_bind()
    names = {table.name for table in ENTERPRISE_TABLES}
    # Remoção em ordem inversa para preservar as dependências.
    for table in reversed(Base.metadata.sorted_tables):
        if table.name in names:
            table.drop(bind=bind, checkfirst=True)
