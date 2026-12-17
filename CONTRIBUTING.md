# guia de contribuição — cs-erp

obrigado por considerar contribuir com o cs-erp. este guia descreve o fluxo recomendado para propor correções, funcionalidades, testes, documentação e melhorias de infraestrutura.

o projeto está em desenvolvimento ativo. diretórios, documentos de planejamento e telas demonstrativas não comprovam, isoladamente, que uma funcionalidade esteja implementada ou pronta para produção. confira o código, os testes e o estado das integrações antes de iniciar uma alteração.

## 1. formas de contribuir

são bem-vindas contribuições para:

- corrigir defeitos reproduzíveis;
- implementar funcionalidades alinhadas aos requisitos;
- ampliar testes automatizados;
- revisar segurança e isolamento entre empresas;
- corrigir barreiras de acessibilidade;
- aprimorar documentação e exemplos;
- identificar problemas de desempenho;
- revisar dependências e configurações;
- melhorar automações de desenvolvimento;
- relatar problemas com informações suficientes para reprodução.

prefira contribuições pequenas, coesas e fáceis de revisar.

## 2. antes de começar

1. consulte o [README.md](README.md) para conhecer o escopo e a situação geral do projeto.
2. leia [ARCHITECTURE.md](ARCHITECTURE.md) e a documentação relacionada ao módulo.
3. pesquise issues e pull requests existentes para evitar trabalho duplicado.
4. verifique se a proposta está alinhada ao planejamento do projeto.
5. para mudanças amplas, abra uma issue de discussão antes de implementar.
6. não utilize dados reais de clientes, credenciais ou informações confidenciais em exemplos.

se não souber onde uma alteração deve ficar, descreva o problema em uma issue e solicite orientação antes de criar uma nova estrutura.

## 3. preparação do ambiente

### requisitos

confirme as versões exigidas nos arquivos de configuração. o projeto utiliza tecnologias como python, node.js e postgresql, além de ferramentas opcionais de contêiner. não presuma versões ou comandos sem verificar a configuração atual.

### obter o código

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
git switch main
git pull origin main
```

### ambiente do servidor

```bash
python -m venv .venv
```

ativação no linux ou macos:

```bash
source .venv/bin/activate
```

ativação no windows powershell:

```powershell
.venv\Scripts\Activate.ps1
```

instale as dependências conforme o arquivo de configuração:

```bash
pip install -e ".[dev]"
```

### interface

```bash
cd frontend
npm install
```

utilize somente os comandos declarados em `frontend/package.json`. confira os scripts disponíveis antes de executar testes, verificações ou compilação.

### variáveis de ambiente

quando disponível, crie uma configuração local a partir do exemplo:

```bash
cp .env.example .env
```

no windows, copie o arquivo pelo explorador ou pelo powershell. utilize valores locais e fictícios. nunca versione nem compartilhe arquivos `.env`, tokens, chaves privadas ou credenciais.

## 4. ramificações de trabalho

não desenvolva diretamente na ramificação `main`. atualize a versão principal e crie uma ramificação específica:

```bash
git switch main
git pull origin main
git switch -c feature/nome-curto
```

prefixos recomendados:

| prefixo | finalidade |
|---|---|
| `feature/` | nova funcionalidade |
| `fix/` | correção de defeito |
| `docs/` | documentação |
| `test/` | testes |
| `refactor/` | reorganização sem mudança intencional de comportamento |
| `security/` | segurança |
| `accessibility/` | acessibilidade |
| `build/` | dependências e construção |
| `ci/` | integração contínua |

utilize nomes curtos, em minúsculas e separados por hífen.

## 5. planejamento e critérios de aceite

antes de implementar, registre:

- problema que será resolvido;
- comportamento atual e comportamento esperado;
- usuários, módulos e processos afetados;
- regras de negócio envolvidas;
- impacto no banco de dados e nas integrações;
- riscos de segurança e privacidade;
- critérios objetivos de aceite;
- testes necessários para demonstrar o resultado.

prefira critérios verificáveis. exemplo: “um usuário sem permissão de estoque recebe resposta de acesso negado ao consultar movimentações”, em vez de “melhorar permissões”.

## 6. padrões de implementação

### servidor e api

- mantenha rotas, esquemas, serviços e persistência com responsabilidades distintas;
- valide os dados recebidos pela api;
- concentre regras de negócio na camada apropriada;
- utilize transações em operações que precisam ser atômicas;
- prefira consultas parametrizadas e recursos do orm;
- trate erros de forma consistente;
- não exponha rastreamentos de pilha, segredos ou detalhes internos em respostas públicas;
- verifique autorização no servidor em todas as operações protegidas;
- preserve o isolamento por empresa e filial;
- documente alterações em contratos e respostas da api.

### interface

- prefira componentes pequenos e reutilizáveis;
- separe estado de interface das regras de domínio;
- mantenha tipagem explícita e evite `any` sem justificativa;
- trate carregamento, erro, sucesso e ausência de resultados;
- associe rótulos aos campos e mensagens de validação;
- garanta navegação por teclado e foco visível;
- evite chamadas duplicadas e regras de validação inconsistentes;
- não inclua segredos ou credenciais no código enviado ao navegador;
- respeite os critérios de [ACCESSIBILITY.md](ACCESSIBILITY.md).

### banco de dados

- crie migrações versionadas para alterações estruturais;
- revise índices, chaves estrangeiras e restrições;
- considere volume de dados e consultas frequentes;
- evite migrações destrutivas sem plano de transição;
- documente mudanças incompatíveis;
- teste atualização e, quando necessário, reversão em banco descartável;
- preserve integridade e isolamento dos dados empresariais.

### documentação

- escreva em português claro e consistente;
- atualize os documentos afetados pela mudança;
- inclua exemplos reproduzíveis e pré-requisitos;
- identifique o que está implementado, planejado ou experimental;
- não registre dados secretos ou informações pessoais;
- confira se links relativos apontam para arquivos existentes, respeitando maiúsculas e minúsculas.

## 7. segurança e isolamento empresarial

toda contribuição que envolva dados protegidos deve avaliar:

- autenticação da identidade;
- autorização para a ação específica;
- escopo de empresa e filial;
- validação de identificadores fornecidos pelo cliente;
- exposição indireta por listagens, filtros, relatórios e exportações;
- registros de auditoria;
- dados incluídos em logs e mensagens de erro.

não confie em identificadores enviados pelo navegador como prova de autorização. o servidor deve determinar o escopo permitido com base na identidade autenticada e nas regras do sistema.

não publique detalhes exploráveis de vulnerabilidades em issues públicas. siga o processo descrito em [SECURITY.md](SECURITY.md).

## 8. testes e validação

selecione os testes adequados ao escopo. os comandos abaixo são referências e devem ser confirmados nos arquivos de configuração atuais.

### servidor

```bash
pytest
ruff check backend
```

### interface

```bash
cd frontend
npm test
npm run build
```

se um comando não estiver configurado, não o apresente como executado. registre claramente os comandos disponíveis, os resultados obtidos e as limitações da validação.

### cenários importantes

- entradas válidas e inválidas;
- usuários autenticados e não autenticados;
- usuários autorizados e não autorizados;
- tentativas de acesso entre empresas distintas;
- registros inexistentes;
- duplicidade e conflito;
- concorrência e atualização simultânea;
- indisponibilidade de banco ou serviço externo;
- campos opcionais e limites;
- estados vazios e mensagens de erro;
- navegação por teclado e leitor de tela, quando aplicável.

## 9. padrão de commits

utilize mensagens curtas, em português, com tipo e escopo:

```text
feat(estoque): adicionar consulta de movimentações
fix(financeiro): validar vencimento de lançamento
test(clientes): cobrir isolamento empresarial
docs(api): explicar respostas de erro
refactor(usuarios): separar regra de autenticação
```

cada commit deve representar uma alteração coerente. evite mensagens vagas como “ajustes”, “mais coisas” ou “final”.

## 10. abertura de pull request

antes de abrir uma solicitação de integração:

1. atualize sua ramificação com a versão atual de `main`;
2. revise o diff completo;
3. remova arquivos temporários, registros e segredos;
4. execute os testes pertinentes;
5. confirme que a documentação está atualizada;
6. verifique se não há alterações alheias à proposta;
7. descreva limitações e riscos conhecidos.

### modelo de descrição

```markdown
## objetivo
Explique o problema e o resultado esperado.

## alterações
- Liste as principais mudanças.

## como validar
- Informe comandos e passos reproduzíveis.

## testes executados
- Liste os testes e os resultados reais.

## segurança e dados
- Explique impactos em autenticação, autorização e isolamento.

## acessibilidade
- Informe as verificações relevantes para a interface.

## limitações conhecidas
- Registre o que ainda não foi coberto.

## issue relacionada
- Referencie a issue, quando existir.
```

não afirme que testes passaram se eles não foram executados. inclua evidências resumidas quando isso facilitar a revisão, sem expor informações sensíveis.

## 11. processo de revisão

revisores podem avaliar:

- aderência aos requisitos e critérios de aceite;
- clareza, manutenção e simplicidade da solução;
- compatibilidade com a arquitetura;
- cobertura e qualidade dos testes;
- segurança e isolamento empresarial;
- acessibilidade e usabilidade;
- impacto no banco e nas integrações;
- documentação e operação.

responda aos apontamentos de forma objetiva. em caso de discordância, apresente justificativa técnica e alternativa. não solicite integração enquanto existirem bloqueadores relevantes sem tratamento.

## 12. critérios de conclusão

uma contribuição estará apta à aprovação quando:

- atender ao objetivo e aos critérios de aceite;
- não contiver segredos ou dados reais indevidos;
- respeitar padrões e limites arquiteturais;
- incluir testes pertinentes;
- possuir documentação atualizada;
- não introduzir regressões conhecidas;
- tiver os pontos de revisão resolvidos;
- apresentar resultados reais das verificações compatíveis com o escopo.

a aprovação de uma pull request não significa que todo o produto esteja pronto para produção.

## 13. mudanças de alto impacto

discuta previamente alterações que:

- modifiquem autenticação, autorização ou sessões;
- alterem isolamento entre empresas;
- removam ou renomeiem campos persistidos;
- modifiquem contratos públicos da api;
- adicionem dependências relevantes;
- alterem processos de publicação;
- envolvam dados pessoais ou financeiros;
- modifiquem estratégias de backup ou recuperação.

mudanças incompatíveis devem descrever migração, impacto e plano de retorno.

## 14. conduta, autoria e licenças

todas as pessoas devem seguir o [código de conduta](CODE_OF_CONDUCT.md). mantenha discussões respeitosas, técnicas e objetivas. não publique informações confidenciais em issues ou pull requests.

preserve avisos de direitos autorais e licenças de dependências. antes de incorporar código, imagens ou documentação de terceiros, verifique a licença e registre a atribuição exigida. não inclua materiais cujo direito de uso não esteja claro.

## 15. dúvidas e suporte

consulte a documentação do diretório `documentacao/` e os canais indicados em [SUPPORT.md](SUPPORT.md). para propor uma melhoria, abra uma issue com contexto, impacto e passos para validação.

obrigado por ajudar a tornar o cs-erp mais confiável, seguro, acessível e sustentável.

---
**repositório:** https://github.com/WendellSantoss/cs-erp  
**documento:** guia de contribuição  
**idioma:** português