# estratégia de qualidade, verificação e validação

## 1. objetivo

definir garantia da qualidade para prevenção de defeitos, testes automatizados, contratos, segurança, desempenho, acessibilidade, revisão técnica e evidências de aceite. qualidade é propriedade contínua; um pipeline aprovado não comprova adequação integral ao uso empresarial.

## 2. dimensões de qualidade

| dimensão | objetivo | evidência |
|---|---|---|
| correção funcional | regras produzem resultados esperados | testes de domínio |
| integridade | dados preservam invariantes | testes de banco e concorrência |
| segurança | acesso e dados protegidos | testes negativos e revisão |
| compatibilidade | contratos preservados | testes de api e build |
| desempenho | cenários atendem metas | carga e perfil |
| usabilidade | fluxos compreensíveis | avaliação de tarefas |
| acessibilidade | interface operável | testes semânticos e manuais |
| manutenibilidade | evolução com risco controlado | revisão e análise estática |
| operabilidade | falhas diagnosticáveis | logs, métricas e runbooks |

## 3. pirâmide de testes

### unidade
verificar cálculos, validadores, políticas e transições de estado. testes rápidos, isolados e cobrindo casos válidos, limites e falhas.

### integração
verificar serviços, orm, banco, dependências e módulos. operações transacionais devem ser testadas com banco compatível. recursos específicos de postgresql exigem postgresql real em ambiente descartável.

### api
validar rota, método, payload, autenticação, autorização, código http, serialização, paginação e erros. cobrir sucesso e tentativas não autorizadas.

### interface
validar renderização, formulários, navegação, estados de carregamento, erro, vazio e sucesso, além da integração http.

### ponta a ponta
validar jornadas críticas pela interface, api e persistência. devem ser seletivos, reproduzíveis e executados em ambiente isolado.

## 4. matriz mínima por domínio

| domínio | positivo | negativo | risco especial |
|---|---|---|---|
| plataforma | login autorizado | credencial inválida | sequestro de sessão |
| multiempresa | consulta no próprio escopo | acesso cruzado | vazamento |
| cadastros | criar entidade válida | duplicidade | integridade |
| estoque | entrada e saída válidas | saída superior ao saldo | concorrência |
| financeiro | criar e liquidar título | baixa duplicada | precisão monetária |
| compras | pedido e recebimento | recebimento duplicado | duplicidade |
| vendas | pedido válido | transição inválida | reserva |
| relatórios | consulta paginada | filtro sem autorização | exposição e carga |

## 5. segurança e persistência

verificar autenticação ausente, inválida e expirada; autorização insuficiente; manipulação de identificadores; isolamento entre empresas; entradas inválidas; payloads excessivos; mensagens sem detalhes internos; proteção de segredos; limites de paginação; constraints; rollback; migrações e concorrência.

testes de segurança devem ocorrer somente em ambientes próprios e autorizados.

## 6. qualidade estática e frontend

executar lint, formatação, análise de tipos e compilação configuradas no projeto. falhas devem ser corrigidas ou justificadas com escopo restrito. frontend deve contemplar responsividade, navegação por teclado, rótulos, contraste, validação e tratamento de falhas. build bem-sucedido não comprova acessibilidade integral.

## 7. dados de teste

utilizar fixtures determinísticas e fábricas de dados. não incluir credenciais reais, dados pessoais ou dumps de produção. cada teste deve controlar seu estado e limpar recursos temporários.

## 8. integração contínua

a ci deve executar verificações reproduzíveis para backend e frontend. a definição efetiva deve ser conferida em .github/workflows/ci.yml. aprovação significa somente que os jobs configurados foram concluídos no commit avaliado; não equivale a carga, homologação, revisão independente ou auditoria de segurança.

## 9. critérios para revisão

- requisito e comportamento esperado identificados.
- implementação limitada ao escopo.
- testes para comportamento novo ou corrigido.
- migrações revisadas quando aplicável.
- tratamento de erro e autorização verificados.
- documentação atualizada.
- nenhum segredo ou dado sensível adicionado.
- comandos executados e resultados informados.

## 10. critérios de saída e evidências

a alteração está apta à integração quando critérios de aceite forem satisfeitos, testes relevantes passarem, análise estática não apresentar falhas injustificadas, revisão estiver concluída e riscos residuais estiverem documentados.

cada pull request deve informar motivação, requisitos atendidos, componentes impactados, migrações, testes executados com resultado real, evidências úteis, riscos conhecidos e plano de reversão para mudanças críticas.

## 11. métricas

métricas candidatas: taxa de falhas, tempo de recuperação, defeitos reabertos, cobertura de cenários críticos, duração do pipeline, latência por endpoint e vulnerabilidades abertas. cobertura de linhas isoladamente não é indicador absoluto. cada métrica precisa de definição, fonte, periodicidade e responsável.
