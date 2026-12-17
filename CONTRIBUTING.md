# Guia de contribuição — cs-erp

Obrigado por considerar contribuir com o cs-erp. Este guia descreve o fluxo recomendado para propor correções, funcionalidades, testes, documentação e melhorias de infraestrutura.

O projeto está em desenvolvimento ativo. Diretórios, documentos de planejamento e telas demonstrativas não comprovam, isoladamente, que uma funcionalidade esteja implementada ou pronta para produção. Confira o código, os testes e o estado das integrações antes de iniciar uma alteração.

## 1. Formas de contribuir

São bem-vindas contribuições para:

- Corrigir defeitos reproduzíveis;
- Implementar funcionalidades alinhadas aos requisitos;
- Ampliar testes automatizados;
- Revisar segurança e isolamento entre empresas;
- Corrigir barreiras de acessibilidade;
- Aprimorar documentação e exemplos;
- Identificar problemas de desempenho;
- Revisar dependências e configurações;
- Melhorar automações de desenvolvimento;
- Relatar problemas com informações suficientes para reprodução.

Prefira contribuições pequenas, coesas e fáceis de revisar.

## 2. Antes de começar

1. Consulte o [README.md](README.md) para conhecer o escopo e a situação geral do projeto.
2. Leia [ARCHITECTURE.md](ARCHITECTURE.md) e a documentação relacionada ao módulo.
3. Pesquise issues e pull requests existentes para evitar trabalho duplicado.
4. Verifique se a proposta está alinhada ao planejamento do projeto.
5. Para mudanças amplas, abra uma issue de discussão antes de implementar.
6. Não utilize dados reais de clientes, credenciais ou informações confidenciais em exemplos.

Se não souber onde uma alteração deve ficar, descreva o problema em uma issue e solicite orientação antes de criar uma nova estrutura.

## 3. Preparação do ambiente

### Requisitos

Confirme as versões exigidas nos arquivos de configuração. O projeto utiliza tecnologias como python, node.js e postgresql, além de ferramentas opcionais de contêiner. Não presuma versões ou comandos sem verificar a configuração atual.

### Obter o código

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
git switch main
git pull origin main
```

### Ambiente do servidor

```bash
python -m venv .venv
```

Ativação no linux ou macos:

```bash
source .venv/bin/activate
```

Ativação no windows powershell:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências conforme o arquivo de configuração:

```bash
pip install -e ".[dev]"
```

### Interface

```bash
cd frontend
npm install
```

Utilize somente os comandos declarados em `frontend/package.json`. Confira os scripts disponíveis antes de executar testes, verificações ou compilação.

### Variáveis de ambiente

Quando disponível, crie uma configuração local a partir do exemplo:

```bash
cp .env.example .env
```

No windows, copie o arquivo pelo explorador ou pelo powershell. Utilize valores locais e fictícios. Nunca versione nem compartilhe arquivos `.env`, tokens, chaves privadas ou credenciais.

## 4. Ramificações de trabalho

Não desenvolva diretamente na ramificação `main`. Atualize a versão principal e crie uma ramificação específica:

```bash
git switch main
git pull origin main
git switch -c feature/nome-curto
```

Prefixos recomendados:

| Prefixo | finalidade |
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

Utilize nomes curtos, em minúsculas e separados por hífen.

## 5. Planejamento e critérios de aceite

Antes de implementar, registre:

- Problema que será resolvido;
- Comportamento atual e comportamento esperado;
- Usuários, módulos e processos afetados;
- Regras de negócio envolvidas;
- Impacto no banco de dados e nas integrações;
- Riscos de segurança e privacidade;
- Critérios objetivos de aceite;
- Testes necessários para demonstrar o resultado.

Prefira critérios verificáveis. Exemplo: “um usuário sem permissão de estoque recebe resposta de acesso negado ao consultar movimentações”, em vez de “melhorar permissões”.

## 6. Padrões de implementação

### Servidor e api

- Mantenha rotas, esquemas, serviços e persistência com responsabilidades distintas;
- Valide os dados recebidos pela api;
- Concentre regras de negócio na camada apropriada;
- Utilize transações em operações que precisam ser atômicas;
- Prefira consultas parametrizadas e recursos do orm;
- Trate erros de forma consistente;
- Não exponha rastreamentos de pilha, segredos ou detalhes internos em respostas públicas;
- Verifique autorização no servidor em todas as operações protegidas;
- Preserve o isolamento por empresa e filial;
- Documente alterações em contratos e respostas da api.

### Interface

- Prefira componentes pequenos e reutilizáveis;
- Separe estado de interface das regras de domínio;
- Mantenha tipagem explícita e evite `any` sem justificativa;
- Trate carregamento, erro, sucesso e ausência de resultados;
- Associe rótulos aos campos e mensagens de validação;
- Garanta navegação por teclado e foco visível;
- Evite chamadas duplicadas e regras de validação inconsistentes;
- Não inclua segredos ou credenciais no código enviado ao navegador;
- Respeite os critérios de [ACCESSIBILITY.md](ACCESSIBILITY.md).

### Banco de dados

- Crie migrações versionadas para alterações estruturais;
- Revise índices, chaves estrangeiras e restrições;
- Considere volume de dados e consultas frequentes;
- Evite migrações destrutivas sem plano de transição;
- Documente mudanças incompatíveis;
- Teste atualização e, quando necessário, reversão em banco descartável;
- Preserve integridade e isolamento dos dados empresariais.

### Documentação

- Escreva em português claro e consistente;
- Atualize os documentos afetados pela mudança;
- Inclua exemplos reproduzíveis e pré-requisitos;
- Identifique o que está implementado, planejado ou experimental;
- Não registre dados secretos ou informações pessoais;
- Confira se links relativos apontam para arquivos existentes, respeitando maiúsculas e minúsculas.

## 7. Segurança e isolamento empresarial

Toda contribuição que envolva dados protegidos deve avaliar:

- Autenticação da identidade;
- Autorização para a ação específica;
- Escopo de empresa e filial;
- Validação de identificadores fornecidos pelo cliente;
- Exposição indireta por listagens, filtros, relatórios e exportações;
- Registros de auditoria;
- Dados incluídos em logs e mensagens de erro.

Não confie em identificadores enviados pelo navegador como prova de autorização. O servidor deve determinar o escopo permitido com base na identidade autenticada e nas regras do sistema.

Não publique detalhes exploráveis de vulnerabilidades em issues públicas. Siga o processo descrito em [SECURITY.md](SECURITY.md).

## 8. Testes e validação

Selecione os testes adequados ao escopo. Os comandos abaixo são referências e devem ser confirmados nos arquivos de configuração atuais.

### Servidor

```bash
pytest
ruff check backend
```

### Interface

```bash
cd frontend
npm test
npm run build
```

Se um comando não estiver configurado, não o apresente como executado. Registre claramente os comandos disponíveis, os resultados obtidos e as limitações da validação.

### Cenários importantes

- Entradas válidas e inválidas;
- Usuários autenticados e não autenticados;
- Usuários autorizados e não autorizados;
- Tentativas de acesso entre empresas distintas;
- Registros inexistentes;
- Duplicidade e conflito;
- Concorrência e atualização simultânea;
- Indisponibilidade de banco ou serviço externo;
- Campos opcionais e limites;
- Estados vazios e mensagens de erro;
- Navegação por teclado e leitor de tela, quando aplicável.

## 9. Padrão de commits

Utilize mensagens curtas, em português, com tipo e escopo:

```text
feat(estoque): adicionar consulta de movimentações
fix(financeiro): validar vencimento de lançamento
test(clientes): cobrir isolamento empresarial
docs(api): explicar respostas de erro
refactor(usuarios): separar regra de autenticação
```

Cada commit deve representar uma alteração coerente. Evite mensagens vagas como “ajustes”, “mais coisas” ou “final”.

## 10. Abertura de pull request

Antes de abrir uma solicitação de integração:

1. Atualize sua ramificação com a versão atual de `main`;
2. Revise o diff completo;
3. Remova arquivos temporários, registros e segredos;
4. Execute os testes pertinentes;
5. Confirme que a documentação está atualizada;
6. Verifique se não há alterações alheias à proposta;
7. Descreva limitações e riscos conhecidos.

### Modelo de descrição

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

Não afirme que testes passaram se eles não foram executados. Inclua evidências resumidas quando isso facilitar a revisão, sem expor informações sensíveis.

## 11. Processo de revisão

Revisores podem avaliar:

- Aderência aos requisitos e critérios de aceite;
- Clareza, manutenção e simplicidade da solução;
- Compatibilidade com a arquitetura;
- Cobertura e qualidade dos testes;
- Segurança e isolamento empresarial;
- Acessibilidade e usabilidade;
- Impacto no banco e nas integrações;
- Documentação e operação.

Responda aos apontamentos de forma objetiva. Em caso de discordância, apresente justificativa técnica e alternativa. Não solicite integração enquanto existirem bloqueadores relevantes sem tratamento.

## 12. Critérios de conclusão

Uma contribuição estará apta à aprovação quando:

- Atender ao objetivo e aos critérios de aceite;
- Não contiver segredos ou dados reais indevidos;
- Respeitar padrões e limites arquiteturais;
- Incluir testes pertinentes;
- Possuir documentação atualizada;
- Não introduzir regressões conhecidas;
- Tiver os pontos de revisão resolvidos;
- Apresentar resultados reais das verificações compatíveis com o escopo.

A aprovação de uma pull request não significa que todo o produto esteja pronto para produção.

## 13. Mudanças de alto impacto

Discuta previamente alterações que:

- Modifiquem autenticação, autorização ou sessões;
- Alterem isolamento entre empresas;
- Removam ou renomeiem campos persistidos;
- Modifiquem contratos públicos da api;
- Adicionem dependências relevantes;
- Alterem processos de publicação;
- Envolvam dados pessoais ou financeiros;
- Modifiquem estratégias de backup ou recuperação.

Mudanças incompatíveis devem descrever migração, impacto e plano de retorno.

## 14. Conduta, autoria e licenças

Todas as pessoas devem seguir o [código de conduta](CODE_OF_CONDUCT.md). Mantenha discussões respeitosas, técnicas e objetivas. Não publique informações confidenciais em issues ou pull requests.

Preserve avisos de direitos autorais e licenças de dependências. Antes de incorporar código, imagens ou documentação de terceiros, verifique a licença e registre a atribuição exigida. Não inclua materiais cujo direito de uso não esteja claro.

## 15. Dúvidas e suporte

Consulte a documentação do diretório `documentacao/` e os canais indicados em [SUPPORT.md](SUPPORT.md). Para propor uma melhoria, abra uma issue com contexto, impacto e passos para validação.

Obrigado por ajudar a tornar o cs-erp mais confiável, seguro, acessível e sustentável.

---
**repositório:** https://github.com/WendellSantoss/cs-erp  
**documento:** guia de contribuição  
**idioma:** português