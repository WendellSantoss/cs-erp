# catálogo de fluxos operacionais

este documento descreve o núcleo de workflows exposto pela api. os dados são persistidos nas tabelas operacionais existentes (erp_records e erp_documents), sempre vinculados à empresa autenticada. operações de estoque também geram lançamentos no livro de movimentos.

## endpoints

prefixo: /api/v1/workflows

| método | rota | finalidade |
|---|---|---|
| post | /{modulo}/{operacao} | criar registro ou documento operacional |
| get | /{modulo}/{operacao} | consultar fluxo com paginação |
| patch | /{modulo}/{operacao}/{id}/situacao | alterar situação de registros com transição validada |
| patch | /estoque/reservas/{id}/cancelar | cancelar reserva ativa |
| get | /indicadores-resumo | consolidar registros, documentos e vencimentos |
| get | /auditoria | consultar eventos de auditoria da empresa (administrador) |
| get | /relatorio-csv/{modulo} | exportar registros e documentos em csv com proteção contra fórmulas |

todas as rotas exigem autenticação bearer. a autorização verifica os papéis vinculados ao usuário e o escopo da empresa.

## matriz de operações

| domínio | operações |
|---|---|
| compras | requisições, cotações, pedidos e recebimentos |
| vendas | orçamentos, pedidos, faturamentos e devoluções |
| estoque | inventários, transferências, reservas e rastreabilidade |
| logística | rotas, entregas, veículos e acompanhamentos |
| agricultura | propriedades, safras, talhões e atividades de campo |
| indústria | ordens de produção, materiais e inspeções de qualidade |
| pessoas | funcionários, equipes e departamentos |
| administração | permissões e configurações |

## contrato de criação

exemplo de requisição para criar uma cotação:

```http
POST /api/v1/workflows/compras/cotacoes
Authorization: Bearer <token>
Content-Type: application/json
```

```json
{
  "codigo": "COT-2026-001",
  "titulo": "Cotação de materiais",
  "descricao": "Aquisição para reposição",
  "parceiro": "Fornecedor Alfa",
  "valor": "1250.00",
  "data_emissao": "2026-12-01",
  "data_vencimento": "2026-12-15",
  "dados": {
    "prazo_entrega_dias": 5,
    "centro_custo": "OPERACAO"
  }
}
```

o campo dados permite atributos complementares do domínio. identificadores, valores e datas essenciais são validados pela api.

## regras de estoque implementadas

- transferência exige produto e depósitos ativos da mesma empresa.
- origem e destino precisam ser diferentes.
- quantidade deve ser positiva.
- a transferência cria dois movimentos no mesmo commit: saída da origem e entrada no destino.
- reserva ativa reduz o saldo disponível, sem alterar o saldo físico.
- saídas manuais e transferências verificam o saldo disponível após reservas.
- cancelamento de reserva libera a quantidade reservada.
- o endpoint de saldo apresenta saldo físico, reservado e disponível.

para transferir estoque, envie em dados:

```json
{
  "produto_id": 10,
  "deposito_origem_id": 2,
  "deposito_destino_id": 3,
  "quantidade": "12.500"
}
```

para reservar estoque:

```json
{
  "produto_id": 10,
  "deposito_id": 2,
  "quantidade": "4.000"
}
```

## situações e auditoria

registros operacionais podem seguir as transições permitidas: ativo para em_andamento e concluido, com caminhos de pausa, reativação ou cancelamento previstos pela api. transições inválidas retornam http 409.

criação, alteração de situação, cancelamento de reserva e movimentações relevantes são registrados na trilha de auditoria com usuário, empresa, recurso e detalhes da operação.

## indicadores e exportação

o endpoint get /api/v1/workflows/indicadores-resumo retorna totais por módulo, situação de documentos, valores agregados e documentos vencidos. a api disponibiliza exportação csv consolidada de registros e documentos por módulo em get /api/v1/workflows/relatorio-csv/{modulo}. o workspace também mantém a exportação de documentos em get /api/v1/workspace/reports/documents.csv?module=<modulo>.

## limites atuais

o núcleo padroniza persistência, consulta, autorização, auditoria e transições. algumas áreas ainda precisam de entidades e regras especializadas antes de serem consideradas completas, incluindo cálculo de impostos e emissão fiscal, composição de cotações e pedidos, roteirização geográfica, telemetria de frota, planejamento agrícola, ficha técnica e apontamento de produção, folha de pagamento e administração de papéis com aprovação formal. os atributos complementares em json não substituem esses modelos de domínio.


## painéis especializados dos domínios

a central de operações apresenta painéis específicos para compras, vendas, logística, agricultura, indústria, pessoas, ativos e administração. os indicadores são calculados a partir dos registros e documentos persistidos no escopo da empresa autenticada, e não de dados demonstrativos.

| domínio | indicadores e acompanhamento |
|---|---|
| compras | requisições, cotações, pedidos, recebimentos, devoluções, valor dos pedidos e documentos vencidos |
| vendas | orçamentos, pedidos, faturamentos, devoluções e receita documentada |
| logística | rotas, entregas, ordens de entrega, ocorrências e comprovantes |
| agricultura | propriedades, safras, talhões, culturas, atividades de campo, aplicações e colheitas |
| indústria | ordens de produção, apontamentos, consumo de materiais e controles de qualidade |
| pessoas | funcionários, equipes, departamentos, admissões, avaliações e treinamentos |
| ativos | ativos, equipamentos, planos, ordens de manutenção, inspeções e movimentações |
| administração | perfis, permissões cadastradas, políticas, integrações, solicitações e eventos de conformidade |

as barras de distribuição mostram a quantidade persistida em cada categoria. as métricas monetárias são somatórios dos documentos cadastrados, não representam necessariamente valores faturados, pagos ou conciliados. o painel administrativo consulta a trilha de auditoria existente e respeita a autorização de administrador.

## limites de interpretação dos indicadores

os painéis refletem o nível de estrutura atualmente disponível no núcleo operacional. eles não calculam, por si só, conversão real entre orçamento e pedido, prazo efetivo de entrega, produtividade por hectare, eficiência de linha, absenteísmo, depreciação ou disponibilidade de ativos. esses indicadores exigem atributos de domínio, eventos e regras de negócio adicionais. o cadastro genérico de permissões também não substitui a implementação de uma matriz de autorização com concessão, revogação e aprovação.
