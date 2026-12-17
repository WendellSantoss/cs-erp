# plano de evolução

## etapa 1 — fundação técnica
estrutura modular, configuração por ambiente, postgresql, alembic, rota de verificação de integridade, integração contínua e documentação arquitetural.

## etapa 2 — plataforma e cadastros
empresas, unidades, usuários, autenticação, papéis, permissões, auditoria e isolamento multiempresa.

## etapa 3 — cadastros centrais
clientes, fornecedores, colaboradores, produtos, categorias e unidades de medida.

## etapa 4 — operação principal
estoque e movimentações; compras e recebimentos; vendas e pedidos.

## etapa 5 — financeiro
contas a pagar e receber, caixa, bancos, fluxo de caixa e integração com compras e vendas.

## etapa 6 — domínios especializados
agricultura, indústria, produção, operações, ativos e manutenção.

## etapa 7 — consolidação
relatórios, indicadores, importação/exportação, testes de carga e segurança, observabilidade, cópia de segurança e implantação.

as etapas serão divididas em pull requests pequenas, revisáveis e documentadas.


## camada operacional dos módulos empresariais

a revisão 0004 adiciona persistência multiempresa para cadastros especializados, documentos e notificações. a central de operações oferece interface inicial para consultar e registrar cadastros e documentos de compras, vendas, financeiro, agricultura, indústria, pessoas, ativos, operações e governança. a api registra auditoria nas gravações, valida transições de situação, fornece indicadores agregados e exporta documentos em csv.

**limites desta entrega:** trata-se de uma base operacional genérica, não de módulos especializados completos. ainda precisam ser desenvolvidos cálculos fiscais e contábeis, emissão de nf-e, integrações bancárias, folha de pagamento, custos industriais/agronômicos, rotinas de recebimento e baixa integradas ao estoque, permissões granulares e edição/exclusão com trilhas completas.
