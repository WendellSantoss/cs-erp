# Escopo funcional dos módulos

Este documento descreve o escopo planejado. A presença de um módulo nesta lista não significa que sua funcionalidade já esteja implementada.

## Plataforma e cadastros
Empresas, filiais, usuários, papéis, permissões, clientes, fornecedores, colaboradores, parceiros, unidades de medida e auditoria.

## Financeiro
Contas a pagar e receber, lançamentos, baixas, estornos, contas bancárias, caixa, centros de custo, fluxo de caixa e conciliação.

## Estoque
Produtos, serviços, depósitos, endereços, entradas, saídas, transferências, ajustes, inventário, lotes, validade, rastreabilidade e alertas.

## Compras
Solicitações, cotações, comparação de fornecedores, pedidos, recebimentos, devoluções e avaliação de fornecedores.

## Vendas
Clientes, propostas, pedidos, reserva de estoque, faturamento, devoluções e relatórios comerciais.

## Agricultura
Propriedades, áreas produtivas, talhões, culturas, safras, calendários, insumos, atividades, custos e produtividade.

## Indústria
Produtos, listas de materiais, roteiros, centros de trabalho, ordens de produção, consumo, apontamentos, perdas e rastreabilidade.

## Operações
Tarefas, equipes, escalas, ativos, manutenção, ordens de serviço e indicadores operacionais.

## Relatórios
Painéis por perfil, relatórios filtráveis, exportações controladas e indicadores com origem e período explícitos.

## Integrações previstas
- Vendas pode reservar estoque.
- Compras pode gerar recebimento e entrada de estoque.
- Compras e vendas podem originar títulos financeiros.
- Produção consome insumos e gera produtos acabados.
- Agricultura registra consumo e custos por safra e talhão.

Integrações serão implementadas com transações e trilha de auditoria para evitar duplicidade de lançamentos.
