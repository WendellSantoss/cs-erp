# banco de dados

o postgresql é o banco relacional principal do cs-erp. o esquema será mantido por migrações alembic no backend. os domínios terão ownership explícito das suas tabelas e integrações documentadas.

a estrutura inicial não cria tabelas de negócio. isso será feito junto com o módulo de plataforma (empresas, usuários, papéis e permissões), evitando antecipar um modelo de dados sem regras aprovadas.
