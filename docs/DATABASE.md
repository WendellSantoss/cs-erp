# Banco de dados

## Tecnologia
PostgreSQL, com SQLAlchemy e migrações versionadas pelo Alembic.

## Diretrizes
- Chaves primárias técnicas e identificadores públicos quando necessário.
- Datas armazenadas com fuso horário.
- Valores monetários em unidades mínimas inteiras ou tipos decimais explícitos; nunca usar ponto flutuante.
- Chaves estrangeiras e restrições para integridade.
- Índices orientados às consultas reais.
- Contexto de empresa/unidade em dados multiempresa.
- Campos de criação, atualização e autoria em registros relevantes.
- Migrações reversíveis sempre que possível.

## Domínios previstos
Plataforma; cadastros; financeiro; estoque; compras e vendas; agricultura; indústria; auditoria.

## Integridade
Movimentações de estoque e lançamentos financeiros não devem ser apagados para corrigir erros: devem ser compensados por movimentos ou estornos auditáveis. As regras exatas serão definidas em cada módulo.
