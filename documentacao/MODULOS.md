# escopo funcional dos módulos

este documento descreve o escopo planejado. a presença de um módulo nesta lista não significa que sua funcionalidade já esteja implementada.

## plataforma e cadastros
empresas, filiais, usuários, papéis, permissões, clientes, fornecedores, colaboradores, parceiros, unidades de medida e auditoria.

## financeiro
contas a pagar e receber, lançamentos, baixas, estornos, contas bancárias, caixa, centros de custo, fluxo de caixa e conciliação.

## estoque
produtos, serviços, depósitos, endereços, entradas, saídas, transferências, ajustes, inventário, lotes, validade, rastreabilidade e alertas.

## compras
solicitações, cotações, comparação de fornecedores, pedidos, recebimentos, devoluções e avaliação de fornecedores.

## vendas
clientes, propostas, pedidos, reserva de estoque, faturamento, devoluções e relatórios comerciais.

## agricultura
propriedades, áreas produtivas, talhões, culturas, safras, calendários, insumos, atividades, custos e produtividade.

## indústria
produtos, listas de materiais, roteiros, centros de trabalho, ordens de produção, consumo, apontamentos, perdas e rastreabilidade.

## operações
tarefas, equipes, escalas, ativos, manutenção, ordens de serviço e indicadores operacionais.

## relatórios
painéis por perfil, relatórios filtráveis, exportações controladas e indicadores com origem e período explícitos.

## integrações previstas
- vendas pode reservar estoque.
- compras pode gerar recebimento e entrada de estoque.
- compras e vendas podem originar títulos financeiros.
- produção consome insumos e gera produtos acabados.
- agricultura registra consumo e custos por safra e talhão.

integrações serão implementadas com transações e trilha de auditoria para evitar duplicidade de lançamentos.
