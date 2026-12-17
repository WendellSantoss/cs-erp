# modelo de dados, persistência e integridade transacional

## 1. objetivo e plataforma

estabelecer diretrizes para modelagem relacional, persistência, migrações, consistência transacional e governança de dados. a persistência de referência utiliza postgresql, sqlalchemy e alembic. o banco é a fonte autoritativa dos registros persistidos; validações de domínio e restrições estruturais devem atuar de forma complementar.

sqlite em testes isolados não comprova compatibilidade integral com postgresql. tipos, bloqueios, semântica transacional e recursos específicos devem ser verificados em instância postgresql de teste.

## 2. domínios de dados

| domínio | conjuntos de dados | observação |
|---|---|---|
| plataforma | empresas, filiais, usuários e papéis | identidade e escopo |
| auditoria | eventos de autenticação e operações | retenção controlada |
| cadastros | clientes, fornecedores e produtos | dados mestres multiempresa |
| estoque | depósitos e movimentos | livro de quantidades |
| financeiro | contas, títulos e lançamentos | decimais e estornos |
| compras e vendas | pedidos, itens e estados | integração entre domínios |
| logística | remessas, rotas e eventos | rastreabilidade |

o inventário deve distinguir tabelas presentes nas migrações de entidades planejadas.

## 3. chaves e relacionamentos

cada entidade deve possuir chave primária estável. chaves técnicas não devem carregar significado comercial mutável. identificadores de negócio devem possuir unicidade no escopo correto — global, empresarial ou por filial — explicitada no modelo e na migração.

chaves estrangeiras devem representar relações válidas e definir comportamento de exclusão compatível com o ciclo de vida. exclusão em cascata não deve ser utilizada indiscriminadamente em registros financeiros, movimentos de estoque, auditoria ou entidades históricas.

## 4. isolamento multiempresa

toda entidade operacional pertencente a uma organização deve possuir vínculo verificável com a empresa. o escopo empresarial deriva da identidade autenticada. a api deve filtrar consultas no banco por esse contexto, não apenas carregar registros e verificar posteriormente.

regras mínimas:
- validar a empresa proprietária de cada entidade relacionada;
- impedir associação entre registros de empresas distintas;
- não aceitar company_id arbitrário como autorização;
- aplicar escopo em consultas de coleção e de item;
- cobrir leitura, criação, atualização e exclusão lógica;
- testar identificadores válidos pertencentes a outra organização;
- avaliar restrições compostas para reforçar integridade.

## 5. tipos e precisão

valores monetários devem utilizar numeric/decimal com precisão e escala documentadas, nunca float para cálculos financeiros. regras de arredondamento devem ser explícitas por operação e moeda.

quantidades podem exigir precisão fracionária. cada valor deve possuir unidade de medida definida e conversões controladas.

instantes devem possuir semântica de fuso horário. datas de competência, vencimento e referência contábil não são equivalentes a timestamps de criação. campos textuais devem possuir limites, normalização e validação definidos.

## 6. livro de movimentos de estoque

o estoque deve ser modelado como consequência de movimentos rastreáveis. cada movimento deve registrar, conforme o escopo, produto, depósito, tipo, quantidade, instante, origem, responsável e contexto empresarial.

a saída deve validar disponibilidade dentro de transação protegida contra concorrência. uma consulta de saldo seguida por gravação sem controle transacional não é suficiente. estratégias possíveis incluem bloqueio pessimista de linhas, atualização atômica, isolamento adequado ou mecanismo equivalente comprovadamente correto.

correções devem preferir movimentos compensatórios em vez de alteração silenciosa do histórico. políticas de inventário, reserva, lote, validade e transferência precisam ser especificadas antes da implementação.

## 7. integridade financeira

títulos, lançamentos, baixas e estornos devem possuir relacionamento explícito com a origem. a liquidação deve ser idempotente ou possuir mecanismo equivalente para impedir duplicidade por reenvio. estornos devem referenciar lançamentos originais e preservar auditoria.

o modelo deve distinguir valor original, valor liquidado, saldo pendente, juros, descontos, tarifas e moeda quando esses conceitos fizerem parte do escopo aprovado. estruturas financeiras iniciais não implicam contabilidade fiscal ou conciliação bancária completas.

## 8. transações

uma transação deve abranger todas as alterações necessárias para preservar uma invariável. não manter transações abertas durante chamadas externas lentas. padrões como outbox, idempotência e compensação devem ser introduzidos somente quando houver requisito e desenho operacional definidos.

falhas devem resultar em rollback consistente. testes de integração devem verificar estado final e ausência de efeitos parciais.

## 9. migrações alembic

toda alteração deve modificar modelos coerentemente, gerar migração explícita, revisar upgrade e downgrade, considerar volume e bloqueios, aplicar em banco descartável, validar constraints e índices, testar compatibilidade e documentar riscos.

migrações destrutivas exigem plano de backup, janela de mudança e reversão. não editar migração já aplicada em ambientes compartilhados sem processo formal.

## 10. índices, auditoria e ciclo de vida

índices devem corresponder a consultas reais: filtros por empresa, chaves estrangeiras, estados, datas e ordenações. avaliar planos com explain/explain analyze. evitar consultas sem paginação, n+1, filtros somente em memória e exportações sem limite.

eventos de auditoria devem responder quem realizou a operação, quando, em qual contexto e qual entidade foi afetada, sem duplicar dados pessoais ou segredos. definir classificação, retenção, descarte, anonimização e controle de acesso.

## 11. backup e restauração

a estratégia deve especificar frequência, retenção, criptografia, localização, responsáveis, rpo e rto aprovados. esses objetivos devem refletir impacto operacional e capacidade de infraestrutura. testes periódicos devem verificar integridade, consistência referencial e tempo de recuperação.

## 12. checklist de revisão

- [ ] entidade e finalidade documentadas.
- [ ] proprietário do dado e escopo empresarial definidos.
- [ ] chaves e relacionamentos revisados.
- [ ] unicidade e nulabilidade justificadas.
- [ ] tipos, precisão e unidades definidos.
- [ ] índices baseados em consultas previstas.
- [ ] exclusão e retenção definidas.
- [ ] migração criada e revisada.
- [ ] testes de integridade e isolamento adicionados.
- [ ] concorrência avaliada para operações críticas.
- [ ] backup e reversão considerados.
