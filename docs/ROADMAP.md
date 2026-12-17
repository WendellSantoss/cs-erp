# Plano de evolução

## Etapa 1 — Fundação técnica
Estrutura modular, configuração por ambiente, PostgreSQL, Alembic, endpoint de saúde, CI e documentação arquitetural.

## Etapa 2 — Plataforma e cadastros
Empresas, unidades, usuários, autenticação, papéis, permissões, auditoria e isolamento multiempresa.

## Etapa 3 — Cadastros centrais
Clientes, fornecedores, colaboradores, produtos, categorias e unidades de medida.

## Etapa 4 — Operação principal
Estoque e movimentações; compras e recebimentos; vendas e pedidos.

## Etapa 5 — Financeiro
Contas a pagar e receber, caixa, bancos, fluxo de caixa e integração com compras e vendas.

## Etapa 6 — Domínios especializados
Agricultura, indústria, produção, operações, ativos e manutenção.

## Etapa 7 — Consolidação
Relatórios, indicadores, importação/exportação, testes de carga e segurança, observabilidade, backup e implantação.

As etapas serão divididas em Pull Requests pequenas, revisáveis e documentadas.
