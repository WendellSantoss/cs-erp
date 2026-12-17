# modelo de dados relacional do cs-erp

## objetivo e escopo

a revisão `0006_dominio_empresarial` acrescenta entidades relacionais para os domínios de compras, vendas, logística, agricultura, indústria, recursos humanos, ativos e administração. ela complementa — não substitui — as tabelas centrais de empresas, filiais, usuários, papéis, clientes, fornecedores, produtos, depósitos, movimentos de estoque e financeiro.

os registros de domínio carregam `company_id` obrigatório. chaves estrangeiras conectam os processos aos cadastros mestres existentes. valores monetários e quantidades usam `NUMERIC` para evitar imprecisão de ponto flutuante; datas operacionais usam `DATE` ou `TIMESTAMP`.

## entidades por domínio

| domínio | tabelas |
|---|---|
| compras | `purchase_requests`, `purchase_request_items`, `purchase_orders`, `purchase_order_items`, `goods_receipts`, `goods_receipt_items` |
| vendas | `sales_opportunities`, `sales_orders`, `sales_order_items`, `sales_invoices` |
| logística | `fleet_vehicles`, `deliveries`, `delivery_items`, `delivery_occurrences` |
| agricultura | `farm_properties`, `farm_plots`, `crop_seasons`, `field_activities`, `harvests` |
| indústria | `production_orders`, `production_materials`, `quality_inspections` |
| rh | `departments`, `employees`, `employee_contracts`, `trainings`, `employee_trainings` |
| ativos | `assets`, `maintenance_orders`, `asset_movements` |
| administração | `permissions`, `role_permissions`, `access_requests`, `approvals`, `integration_connections`, `integration_executions` |

## relacionamentos principais

- uma requisição de compra pode originar pedidos; cada pedido possui itens e pode receber entregas parciais registradas em recebimentos.
- uma oportunidade comercial pode originar um pedido de venda; o pedido possui itens e pode ser faturado.
- entregas podem estar associadas a pedidos, veículos, motoristas cadastrados como funcionários, itens e ocorrências.
- uma propriedade agrícola contém talhões; talhões recebem safras; safras possuem atividades e registros de colheita.
- ordens de produção referenciam produtos e depósitos; materiais consumidos e inspeções de qualidade ficam vinculados à ordem.
- funcionários podem pertencer a departamentos, possuir contratos e participar de treinamentos.
- ativos podem estar alocados a filiais e depósitos; ordens de manutenção e movimentações preservam histórico.
- papéis existentes recebem permissões; solicitações de acesso e aprovações mantêm responsáveis e estados.
- conexões de integração registram execuções, direção, resultado e quantidade processada.

## restrições e integridade

a modelagem inclui unicidade de códigos por empresa, chaves estrangeiras com políticas de exclusão explícitas e verificações para quantidades e valores não negativos ou positivos conforme o caso. registros históricos importantes usam `RESTRICT` ou `CASCADE` deliberadamente, evitando exclusões acidentais de dados transacionais.

a aplicação ainda precisa validar no serviço a igualdade de `company_id` entre registros relacionados em operações de escrita. uma fk simples garante que o registro referenciado existe, mas não garante sozinha que ele pertença à mesma empresa. esse controle deve permanecer obrigatório na camada de domínio/api e pode ser reforçado em uma revisão posterior com chaves estrangeiras compostas.

## aplicação da migração

na raiz do repositório, com o postgresql disponível e `DATABASE_URL` apontando para ele:

```bash
docker compose up -d banco
cd backend
alembic upgrade head
```

exemplo de variável de ambiente para desenvolvimento local (substitua a senha pela definida no compose):

```dotenv
DATABASE_URL=postgresql+psycopg://cs_erp:SENHA_LOCAL@localhost:5432/cs_erp
```

para listar a revisão aplicada:

```bash
alembic current
alembic history
```

## limites funcionais importantes

a criação das tabelas não equivale à implementação de todos os processos. as entidades fornecem persistência e relacionamentos; ainda são necessários serviços, endpoints, políticas de autorização por operação, validações transacionais, integração com estoque/financeiro, telas específicas, testes de fluxo e regras legais/fiscais aplicáveis.

em particular, `sales_invoices` representa o registro interno de faturamento e não emite nf-e/nfs-e. `approvals` armazena solicitações genéricas de aprovação e não implementa, isoladamente, um motor completo de workflow. segredos de integração devem ficar em cofre/variáveis protegidas; `secret_reference` guarda somente uma referência, nunca credenciais em texto puro.

a revisão atual utiliza os objetos sqlalchemy registrados no pacote de modelos para criar as tabelas. após aplicar a revisão em ambientes compartilhados, não se deve editar retroativamente essas definições para alterar o esquema histórico: toda evolução deve ser feita por uma nova migração alembic.
