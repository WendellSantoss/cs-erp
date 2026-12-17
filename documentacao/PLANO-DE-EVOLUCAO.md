# Plano de evolução

## Etapa 1 — Fundação técnica
Estrutura modular, configuração por ambiente, PostgreSQL, Alembic, rota de verificação de integridade, integração contínua e documentação arquitetural.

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
Relatórios, indicadores, importação/exportação, testes de carga e segurança, observabilidade, cópia de segurança e implantação.

As etapas serão divididas em Pull Requests pequenas, revisáveis e documentadas.


## Camada operacional dos módulos empresariais

A revisão 0004 adiciona persistência multiempresa para cadastros especializados, documentos e notificações. A Central de Operações oferece interface inicial para consultar e registrar cadastros e documentos de compras, vendas, financeiro, agricultura, indústria, pessoas, ativos, operações e governança. A API registra auditoria nas gravações, valida transições de situação, fornece indicadores agregados e exporta documentos em CSV.

**Limites desta entrega:** trata-se de uma base operacional genérica, não de módulos especializados completos. Ainda precisam ser desenvolvidos cálculos fiscais e contábeis, emissão de NF-e, integrações bancárias, folha de pagamento, custos industriais/agronômicos, rotinas de recebimento e baixa integradas ao estoque, permissões granulares e edição/exclusão com trilhas completas.
