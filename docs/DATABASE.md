# Banco de dados

## Tecnologia
PostgreSQL, com SQLAlchemy e migrações versionadas pelo Alembic.

## Domínios e tabelas atuais
| Domínio | Tabelas | Finalidade |
|---|---|---|
| Plataforma | companies, branches, users, roles, user_roles | Organização, unidades e acesso |
| Auditoria | audit_logs | Eventos administrativos e de autenticação |
| Comercial | customers, suppliers | Cadastros de clientes e fornecedores |
| Catálogo | products | Produtos, unidade e preços de custo/venda |
| Estoque | warehouses, stock_movements | Depósitos e livro de movimentos |

## Diretrizes
- Chaves primárias técnicas e identificadores de negócio únicos dentro da empresa.
- Datas armazenadas com fuso horário.
- Valores monetários em tipos decimais explícitos; nunca usar ponto flutuante.
- Quantidades de estoque com precisão decimal.
- Chaves estrangeiras, índices e restrições para integridade.
- Contexto de empresa em todos os dados operacionais multiempresa.
- Migrações reversíveis sempre que possível.

## Integridade
Movimentações de estoque e lançamentos financeiros não devem ser apagados para corrigir erros: devem ser compensados por movimentos ou estornos auditáveis. A saída de estoque é rejeitada quando excede o saldo disponível. Concorrência de movimentações, bloqueios transacionais e inventário físico serão aprofundados nas próximas etapas.

## Próximos domínios
Compras, vendas, financeiro, agricultura, indústria, operações, relatórios e auditoria consultável.
