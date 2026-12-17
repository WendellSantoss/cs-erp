# Estratégia de Qualidade, Verificação e Validação

## 1. Objetivo

Definir garantia da qualidade para prevenção de defeitos, testes automatizados, contratos, segurança, desempenho, acessibilidade, revisão técnica e evidências de aceite. Qualidade é propriedade contínua; um pipeline aprovado não comprova adequação integral ao uso empresarial.

## 2. Dimensões de qualidade

| Dimensão | Objetivo | Evidência |
|---|---|---|
| Correção funcional | Regras produzem resultados esperados | Testes de domínio |
| Integridade | Dados preservam invariantes | Testes de banco e concorrência |
| Segurança | Acesso e dados protegidos | Testes negativos e revisão |
| Compatibilidade | Contratos preservados | Testes de API e build |
| Desempenho | Cenários atendem metas | Carga e perfil |
| Usabilidade | Fluxos compreensíveis | Avaliação de tarefas |
| Acessibilidade | Interface operável | Testes semânticos e manuais |
| Manutenibilidade | Evolução com risco controlado | Revisão e análise estática |
| Operabilidade | Falhas diagnosticáveis | Logs, métricas e runbooks |

## 3. Pirâmide de testes

### Unidade
Verificar cálculos, validadores, políticas e transições de estado. Testes rápidos, isolados e cobrindo casos válidos, limites e falhas.

### Integração
Verificar serviços, ORM, banco, dependências e módulos. Operações transacionais devem ser testadas com banco compatível. Recursos específicos de PostgreSQL exigem PostgreSQL real em ambiente descartável.

### API
Validar rota, método, payload, autenticação, autorização, código HTTP, serialização, paginação e erros. Cobrir sucesso e tentativas não autorizadas.

### Interface
Validar renderização, formulários, navegação, estados de carregamento, erro, vazio e sucesso, além da integração HTTP.

### Ponta a ponta
Validar jornadas críticas pela interface, API e persistência. Devem ser seletivos, reproduzíveis e executados em ambiente isolado.

## 4. Matriz mínima por domínio

| Domínio | Positivo | Negativo | Risco especial |
|---|---|---|---|
| Plataforma | Login autorizado | Credencial inválida | Sequestro de sessão |
| Multiempresa | Consulta no próprio escopo | Acesso cruzado | Vazamento |
| Cadastros | Criar entidade válida | Duplicidade | Integridade |
| Estoque | Entrada e saída válidas | Saída superior ao saldo | Concorrência |
| Financeiro | Criar e liquidar título | Baixa duplicada | Precisão monetária |
| Compras | Pedido e recebimento | Recebimento duplicado | Duplicidade |
| Vendas | Pedido válido | Transição inválida | Reserva |
| Relatórios | Consulta paginada | Filtro sem autorização | Exposição e carga |

## 5. Segurança e persistência

Verificar autenticação ausente, inválida e expirada; autorização insuficiente; manipulação de identificadores; isolamento entre empresas; entradas inválidas; payloads excessivos; mensagens sem detalhes internos; proteção de segredos; limites de paginação; constraints; rollback; migrações e concorrência.

Testes de segurança devem ocorrer somente em ambientes próprios e autorizados.

## 6. Qualidade estática e frontend

Executar lint, formatação, análise de tipos e compilação configuradas no projeto. Falhas devem ser corrigidas ou justificadas com escopo restrito. Frontend deve contemplar responsividade, navegação por teclado, rótulos, contraste, validação e tratamento de falhas. Build bem-sucedido não comprova acessibilidade integral.

## 7. Dados de teste

Utilizar fixtures determinísticas e fábricas de dados. Não incluir credenciais reais, dados pessoais ou dumps de produção. Cada teste deve controlar seu estado e limpar recursos temporários.

## 8. Integração contínua

A CI deve executar verificações reproduzíveis para backend e frontend. A definição efetiva deve ser conferida em .github/workflows/ci.yml. Aprovação significa somente que os jobs configurados foram concluídos no commit avaliado; não equivale a carga, homologação, revisão independente ou auditoria de segurança.

## 9. Critérios para revisão

- Requisito e comportamento esperado identificados.
- Implementação limitada ao escopo.
- Testes para comportamento novo ou corrigido.
- Migrações revisadas quando aplicável.
- Tratamento de erro e autorização verificados.
- Documentação atualizada.
- Nenhum segredo ou dado sensível adicionado.
- Comandos executados e resultados informados.

## 10. Critérios de saída e evidências

A alteração está apta à integração quando critérios de aceite forem satisfeitos, testes relevantes passarem, análise estática não apresentar falhas injustificadas, revisão estiver concluída e riscos residuais estiverem documentados.

Cada pull request deve informar motivação, requisitos atendidos, componentes impactados, migrações, testes executados com resultado real, evidências úteis, riscos conhecidos e plano de reversão para mudanças críticas.

## 11. Métricas

Métricas candidatas: taxa de falhas, tempo de recuperação, defeitos reabertos, cobertura de cenários críticos, duração do pipeline, latência por endpoint e vulnerabilidades abertas. Cobertura de linhas isoladamente não é indicador absoluto. Cada métrica precisa de definição, fonte, periodicidade e responsável.
