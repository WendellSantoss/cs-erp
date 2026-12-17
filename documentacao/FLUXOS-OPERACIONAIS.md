# Catálogo de fluxos operacionais

Este documento descreve o núcleo de workflows exposto pela API. Os dados são persistidos nas tabelas operacionais existentes (erp_records e erp_documents), sempre vinculados à empresa autenticada. Operações de estoque também geram lançamentos no livro de movimentos.

## Endpoints

Prefixo: /api/v1/workflows

| Método | Rota | Finalidade |
|---|---|---|
| POST | /{modulo}/{operacao} | Criar registro ou documento operacional |
| GET | /{modulo}/{operacao} | Consultar fluxo com paginação |
| PATCH | /{modulo}/{operacao}/{id}/situacao | Alterar situação de registros com transição validada |
| PATCH | /estoque/reservas/{id}/cancelar | Cancelar reserva ativa |
| GET | /indicadores-resumo | Consolidar registros, documentos e vencimentos |
| GET | /auditoria | Consultar eventos de auditoria da empresa (administrador) |
| GET | /relatorio-csv/{modulo} | Exportar registros e documentos em CSV com proteção contra fórmulas |

Todas as rotas exigem autenticação Bearer. A autorização verifica os papéis vinculados ao usuário e o escopo da empresa.

## Matriz de operações

| Domínio | Operações |
|---|---|
| Compras | Requisições, cotações, pedidos e recebimentos |
| Vendas | Orçamentos, pedidos, faturamentos e devoluções |
| Estoque | Inventários, transferências, reservas e rastreabilidade |
| Logística | Rotas, entregas, veículos e acompanhamentos |
| Agricultura | Propriedades, safras, talhões e atividades de campo |
| Indústria | Ordens de produção, materiais e inspeções de qualidade |
| Pessoas | Funcionários, equipes e departamentos |
| Administração | Permissões e configurações |

## Contrato de criação

Exemplo de requisição para criar uma cotação:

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

O campo dados permite atributos complementares do domínio. Identificadores, valores e datas essenciais são validados pela API.

## Regras de estoque implementadas

- Transferência exige produto e depósitos ativos da mesma empresa.
- Origem e destino precisam ser diferentes.
- Quantidade deve ser positiva.
- A transferência cria dois movimentos no mesmo commit: saída da origem e entrada no destino.
- Reserva ativa reduz o saldo disponível, sem alterar o saldo físico.
- Saídas manuais e transferências verificam o saldo disponível após reservas.
- Cancelamento de reserva libera a quantidade reservada.
- O endpoint de saldo apresenta saldo físico, reservado e disponível.

Para transferir estoque, envie em dados:

```json
{
  "produto_id": 10,
  "deposito_origem_id": 2,
  "deposito_destino_id": 3,
  "quantidade": "12.500"
}
```

Para reservar estoque:

```json
{
  "produto_id": 10,
  "deposito_id": 2,
  "quantidade": "4.000"
}
```

## Situações e auditoria

Registros operacionais podem seguir as transições permitidas: ativo para em_andamento e concluido, com caminhos de pausa, reativação ou cancelamento previstos pela API. Transições inválidas retornam HTTP 409.

Criação, alteração de situação, cancelamento de reserva e movimentações relevantes são registrados na trilha de auditoria com usuário, empresa, recurso e detalhes da operação.

## Indicadores e exportação

O endpoint GET /api/v1/workflows/indicadores-resumo retorna totais por módulo, situação de documentos, valores agregados e documentos vencidos. A API disponibiliza exportação CSV consolidada de registros e documentos por módulo em GET /api/v1/workflows/relatorio-csv/{modulo}. O workspace também mantém a exportação de documentos em GET /api/v1/workspace/reports/documents.csv?module=<modulo>.

## Limites atuais

O núcleo padroniza persistência, consulta, autorização, auditoria e transições. Algumas áreas ainda precisam de entidades e regras especializadas antes de serem consideradas completas, incluindo cálculo de impostos e emissão fiscal, composição de cotações e pedidos, roteirização geográfica, telemetria de frota, planejamento agrícola, ficha técnica e apontamento de produção, folha de pagamento e administração de papéis com aprovação formal. Os atributos complementares em JSON não substituem esses modelos de domínio.
