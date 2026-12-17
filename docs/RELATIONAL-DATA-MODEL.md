# Modelo de dados relacional do CS-ERP

## Objetivo e escopo

A revisão `0006_dominio_empresarial` acrescenta entidades relacionais para os domínios de Compras, Vendas, Logística, Agricultura, Indústria, Recursos Humanos, Ativos e Administração. Ela complementa — não substitui — as tabelas centrais de empresas, filiais, usuários, papéis, clientes, fornecedores, produtos, depósitos, movimentos de estoque e financeiro.

Os registros de domínio carregam `company_id` obrigatório. Chaves estrangeiras conectam os processos aos cadastros mestres existentes. Valores monetários e quantidades usam `NUMERIC` para evitar imprecisão de ponto flutuante; datas operacionais usam `DATE` ou `TIMESTAMP`.

## Entidades por domínio

| Domínio | Tabelas |
|---|---|
| Compras | `purchase_requests`, `purchase_request_items`, `purchase_orders`, `purchase_order_items`, `goods_receipts`, `goods_receipt_items` |
| Vendas | `sales_opportunities`, `sales_orders`, `sales_order_items`, `sales_invoices` |
| Logística | `fleet_vehicles`, `deliveries`, `delivery_items`, `delivery_occurrences` |
| Agricultura | `farm_properties`, `farm_plots`, `crop_seasons`, `field_activities`, `harvests` |
| Indústria | `production_orders`, `production_materials`, `quality_inspections` |
| RH | `departments`, `employees`, `employee_contracts`, `trainings`, `employee_trainings` |
| Ativos | `assets`, `maintenance_orders`, `asset_movements` |
| Administração | `permissions`, `role_permissions`, `access_requests`, `approvals`, `integration_connections`, `integration_executions` |

## Relacionamentos principais

- Uma requisição de compra pode originar pedidos; cada pedido possui itens e pode receber entregas parciais registradas em recebimentos.
- Uma oportunidade comercial pode originar um pedido de venda; o pedido possui itens e pode ser faturado.
- Entregas podem estar associadas a pedidos, veículos, motoristas cadastrados como funcionários, itens e ocorrências.
- Uma propriedade agrícola contém talhões; talhões recebem safras; safras possuem atividades e registros de colheita.
- Ordens de produção referenciam produtos e depósitos; materiais consumidos e inspeções de qualidade ficam vinculados à ordem.
- Funcionários podem pertencer a departamentos, possuir contratos e participar de treinamentos.
- Ativos podem estar alocados a filiais e depósitos; ordens de manutenção e movimentações preservam histórico.
- Papéis existentes recebem permissões; solicitações de acesso e aprovações mantêm responsáveis e estados.
- Conexões de integração registram execuções, direção, resultado e quantidade processada.

## Restrições e integridade

A modelagem inclui unicidade de códigos por empresa, chaves estrangeiras com políticas de exclusão explícitas e verificações para quantidades e valores não negativos ou positivos conforme o caso. Registros históricos importantes usam `RESTRICT` ou `CASCADE` deliberadamente, evitando exclusões acidentais de dados transacionais.

A aplicação ainda precisa validar no serviço a igualdade de `company_id` entre registros relacionados em operações de escrita. Uma FK simples garante que o registro referenciado existe, mas não garante sozinha que ele pertença à mesma empresa. Esse controle deve permanecer obrigatório na camada de domínio/API e pode ser reforçado em uma revisão posterior com chaves estrangeiras compostas.

## Aplicação da migração

Na raiz do repositório, com o PostgreSQL disponível e `DATABASE_URL` apontando para ele:

```bash
docker compose up -d banco
cd backend
alembic upgrade head
```

Exemplo de variável de ambiente para desenvolvimento local (substitua a senha pela definida no Compose):

```dotenv
DATABASE_URL=postgresql+psycopg://cs_erp:SENHA_LOCAL@localhost:5432/cs_erp
```

Para listar a revisão aplicada:

```bash
alembic current
alembic history
```

## Limites funcionais importantes

A criação das tabelas não equivale à implementação de todos os processos. As entidades fornecem persistência e relacionamentos; ainda são necessários serviços, endpoints, políticas de autorização por operação, validações transacionais, integração com estoque/financeiro, telas específicas, testes de fluxo e regras legais/fiscais aplicáveis.

Em particular, `sales_invoices` representa o registro interno de faturamento e não emite NF-e/NFS-e. `approvals` armazena solicitações genéricas de aprovação e não implementa, isoladamente, um motor completo de workflow. Segredos de integração devem ficar em cofre/variáveis protegidas; `secret_reference` guarda somente uma referência, nunca credenciais em texto puro.

A revisão atual utiliza os objetos SQLAlchemy registrados no pacote de modelos para criar as tabelas. Após aplicar a revisão em ambientes compartilhados, não se deve editar retroativamente essas definições para alterar o esquema histórico: toda evolução deve ser feita por uma nova migração Alembic.
