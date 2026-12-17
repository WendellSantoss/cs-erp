# banco de dados

## tecnologia
postgresql, com sqlalchemy e migrações versionadas pelo alembic.

## domínios e tabelas atuais
| domínio | tabelas | finalidade |
|---|---|---|
| plataforma | companies, branches, users, roles, user_roles | organização, unidades e acesso |
| auditoria | audit_logs | eventos administrativos e de autenticação |
| comercial | customers, suppliers | cadastros de clientes e fornecedores |
| catálogo | products | produtos, unidade e preços de custo/venda |
| estoque | warehouses, stock_movements | depósitos e livro de movimentos |

## diretrizes
- chaves primárias técnicas e identificadores de negócio únicos dentro da empresa.
- datas armazenadas com fuso horário.
- valores monetários em tipos decimais explícitos; nunca usar ponto flutuante.
- quantidades de estoque com precisão decimal.
- chaves estrangeiras, índices e restrições para integridade.
- contexto de empresa em todos os dados operacionais multiempresa.
- migrações reversíveis sempre que possível.

## integridade
movimentações de estoque e lançamentos financeiros não devem ser apagados para corrigir erros: devem ser compensados por movimentos ou estornos auditáveis. a saída de estoque é rejeitada quando excede o saldo disponível. concorrência de movimentações, bloqueios transacionais e inventário físico serão aprofundados nas próximas etapas.

## próximos domínios
compras, vendas, financeiro, agricultura, indústria, operações, relatórios e auditoria consultável.
