# Modelo de Dados, Persistência e Integridade Transacional

## 1. Objetivo e plataforma

Estabelecer diretrizes para modelagem relacional, persistência, migrações, consistência transacional e governança de dados. A persistência de referência utiliza PostgreSQL, SQLAlchemy e Alembic. O banco é a fonte autoritativa dos registros persistidos; validações de domínio e restrições estruturais devem atuar de forma complementar.

SQLite em testes isolados não comprova compatibilidade integral com PostgreSQL. Tipos, bloqueios, semântica transacional e recursos específicos devem ser verificados em instância PostgreSQL de teste.

## 2. Domínios de dados

| Domínio | Conjuntos de dados | Observação |
|---|---|---|
| Plataforma | Empresas, filiais, usuários e papéis | Identidade e escopo |
| Auditoria | Eventos de autenticação e operações | Retenção controlada |
| Cadastros | Clientes, fornecedores e produtos | Dados mestres multiempresa |
| Estoque | Depósitos e movimentos | Livro de quantidades |
| Financeiro | Contas, títulos e lançamentos | Decimais e estornos |
| Compras e vendas | Pedidos, itens e estados | Integração entre domínios |
| Logística | Remessas, rotas e eventos | Rastreabilidade |

O inventário deve distinguir tabelas presentes nas migrações de entidades planejadas.

## 3. Chaves e relacionamentos

Cada entidade deve possuir chave primária estável. Chaves técnicas não devem carregar significado comercial mutável. Identificadores de negócio devem possuir unicidade no escopo correto — global, empresarial ou por filial — explicitada no modelo e na migração.

Chaves estrangeiras devem representar relações válidas e definir comportamento de exclusão compatível com o ciclo de vida. Exclusão em cascata não deve ser utilizada indiscriminadamente em registros financeiros, movimentos de estoque, auditoria ou entidades históricas.

## 4. Isolamento multiempresa

Toda entidade operacional pertencente a uma organização deve possuir vínculo verificável com a empresa. O escopo empresarial deriva da identidade autenticada. A API deve filtrar consultas no banco por esse contexto, não apenas carregar registros e verificar posteriormente.

Regras mínimas:
- validar a empresa proprietária de cada entidade relacionada;
- impedir associação entre registros de empresas distintas;
- não aceitar company_id arbitrário como autorização;
- aplicar escopo em consultas de coleção e de item;
- cobrir leitura, criação, atualização e exclusão lógica;
- testar identificadores válidos pertencentes a outra organização;
- avaliar restrições compostas para reforçar integridade.

## 5. Tipos e precisão

Valores monetários devem utilizar NUMERIC/DECIMAL com precisão e escala documentadas, nunca FLOAT para cálculos financeiros. Regras de arredondamento devem ser explícitas por operação e moeda.

Quantidades podem exigir precisão fracionária. Cada valor deve possuir unidade de medida definida e conversões controladas.

Instantes devem possuir semântica de fuso horário. Datas de competência, vencimento e referência contábil não são equivalentes a timestamps de criação. Campos textuais devem possuir limites, normalização e validação definidos.

## 6. Livro de movimentos de estoque

O estoque deve ser modelado como consequência de movimentos rastreáveis. Cada movimento deve registrar, conforme o escopo, produto, depósito, tipo, quantidade, instante, origem, responsável e contexto empresarial.

A saída deve validar disponibilidade dentro de transação protegida contra concorrência. Uma consulta de saldo seguida por gravação sem controle transacional não é suficiente. Estratégias possíveis incluem bloqueio pessimista de linhas, atualização atômica, isolamento adequado ou mecanismo equivalente comprovadamente correto.

Correções devem preferir movimentos compensatórios em vez de alteração silenciosa do histórico. Políticas de inventário, reserva, lote, validade e transferência precisam ser especificadas antes da implementação.

## 7. Integridade financeira

Títulos, lançamentos, baixas e estornos devem possuir relacionamento explícito com a origem. A liquidação deve ser idempotente ou possuir mecanismo equivalente para impedir duplicidade por reenvio. Estornos devem referenciar lançamentos originais e preservar auditoria.

O modelo deve distinguir valor original, valor liquidado, saldo pendente, juros, descontos, tarifas e moeda quando esses conceitos fizerem parte do escopo aprovado. Estruturas financeiras iniciais não implicam contabilidade fiscal ou conciliação bancária completas.

## 8. Transações

Uma transação deve abranger todas as alterações necessárias para preservar uma invariável. Não manter transações abertas durante chamadas externas lentas. Padrões como outbox, idempotência e compensação devem ser introduzidos somente quando houver requisito e desenho operacional definidos.

Falhas devem resultar em rollback consistente. Testes de integração devem verificar estado final e ausência de efeitos parciais.

## 9. Migrações Alembic

Toda alteração deve modificar modelos coerentemente, gerar migração explícita, revisar upgrade e downgrade, considerar volume e bloqueios, aplicar em banco descartável, validar constraints e índices, testar compatibilidade e documentar riscos.

Migrações destrutivas exigem plano de backup, janela de mudança e reversão. Não editar migração já aplicada em ambientes compartilhados sem processo formal.

## 10. Índices, auditoria e ciclo de vida

Índices devem corresponder a consultas reais: filtros por empresa, chaves estrangeiras, estados, datas e ordenações. Avaliar planos com EXPLAIN/EXPLAIN ANALYZE. Evitar consultas sem paginação, N+1, filtros somente em memória e exportações sem limite.

Eventos de auditoria devem responder quem realizou a operação, quando, em qual contexto e qual entidade foi afetada, sem duplicar dados pessoais ou segredos. Definir classificação, retenção, descarte, anonimização e controle de acesso.

## 11. Backup e restauração

A estratégia deve especificar frequência, retenção, criptografia, localização, responsáveis, RPO e RTO aprovados. Esses objetivos devem refletir impacto operacional e capacidade de infraestrutura. Testes periódicos devem verificar integridade, consistência referencial e tempo de recuperação.

## 12. Checklist de revisão

- [ ] Entidade e finalidade documentadas.
- [ ] Proprietário do dado e escopo empresarial definidos.
- [ ] Chaves e relacionamentos revisados.
- [ ] Unicidade e nulabilidade justificadas.
- [ ] Tipos, precisão e unidades definidos.
- [ ] Índices baseados em consultas previstas.
- [ ] Exclusão e retenção definidas.
- [ ] Migração criada e revisada.
- [ ] Testes de integridade e isolamento adicionados.
- [ ] Concorrência avaliada para operações críticas.
- [ ] Backup e reversão considerados.
