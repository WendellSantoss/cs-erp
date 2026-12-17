# Banco de dados

O PostgreSQL é o banco relacional principal do CS-ERP. O esquema será mantido por migrações Alembic no backend. Os domínios terão ownership explícito das suas tabelas e integrações documentadas.

A estrutura inicial não cria tabelas de negócio. Isso será feito junto com o módulo de plataforma (empresas, usuários, papéis e permissões), evitando antecipar um modelo de dados sem regras aprovadas.
