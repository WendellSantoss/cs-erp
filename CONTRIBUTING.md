# guia completo de contribuição — cs-erp

obrigado por considerar uma contribuição para o cs-erp. este documento apresenta o fluxo recomendado para propor correções, funcionalidades, testes, documentação e melhorias de infraestrutura.

o projeto está em desenvolvimento ativo. antes de iniciar uma implementação, confira o estado atual do código e das chamados: diretórios e documentos de planejamento não garantem que uma funcionalidade esteja pronta.

## 1. formas de contribuir

você pode colaborar de diferentes maneiras:

- corrigindo defeitos reproduzíveis;
- implementando funcionalidades aprovadas;
- melhorando testes automatizados;
- revisando segurança e isolamento empresarial;
- corrigindo problemas de acessibilidade;
- aprimorando documentação e exemplos;
- identificando problemas de desempenho;
- revisando dependências e configurações;
- melhorando automações de desenvolvimento;
- relatando problemas com informações suficientes para reprodução.

contribuições pequenas e bem delimitadas são mais fáceis de revisar e integrar.

## 2. antes de começar

1. leia o [readme](readme.md) para compreender o escopo e o estado do sistema.
2. consulte [architecture.md](architecture.md) e a documentação relacionada ao módulo.
3. pesquise chamados abertas e solicitação de integraçãos existentes.
4. verifique se a mudança proposta está alinhada ao roadmap.
5. para mudanças amplas, abra uma chamado de discussão antes de implementar.
6. não utilize dados reais de clientes, credenciais ou informações confidenciais em exemplos.

se não souber onde uma mudança deve ficar, descreva o problema na chamado e peça orientação antes de criar uma nova estrutura.

## 3. preparação do ambiente

### requisitos gerais

consulte o readme e os arquivos de configuração para confirmar as versões exigidas. em geral, o projeto utiliza python, node.js, postgresql e ferramentas opcionais de contêiner.

### obter o código

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
git switch main
git pull origin main
```

### servidor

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

instale as dependências conforme o arquivo de configuração do projeto:

```bash
pip install -e ".[dev]"
```

### interface

```bash
cd frontend
npm install
```

utilize os comandos declarados em `frontend/package.json`. não presuma que um comando existe sem verificar o arquivo.

### variáveis de ambiente

crie seu arquivo local a partir do exemplo, quando disponível:

```bash
cp .env.example .env
```

no windows, copie o arquivo pelo explorer ou powershell. preencha apenas valores locais e fictícios. nunca compartilhe seu `.env`.

## 4. criar uma ramificação

não desenvolva diretamente em `main`. atualize a ramificação principal e crie uma ramificação específica:

```bash
git switch main
git pull origin main
git switch -c feature/nome-curto
```

prefixos recomendados:

| prefixo | uso |
|---|---|
| `feature/` | nova funcionalidade |
| `fix/` | correção de defeito |
| `docs/` | documentação |
| `test/` | testes |
| `refactor/` | reorganização sem mudança intencional de comportamento |
| `security/` | correção ou melhoria de segurança |
| `accessibility/` | acessibilidade |
| `build/` | dependências e construção |
| `ci/` | integração contínua |

use nomes curtos, em minúsculas e separados por hífen.

## 5. planejamento da alteração

antes de codificar, escreva:
- problema que será resolvido;
- comportamento atual;
- comportamento esperado;
- pessoas ou módulos afetados;
- regras de negócio envolvidas;
- impacto em banco e integrações;
- riscos de segurança e privacidade;
- critérios objetivos de aceite;
- testes que demonstrarão a conclusão.

para uma funcionalidade, prefira critérios verificáveis. exemplo: “um usuário sem permissão de estoque recebe resposta de acesso negado ao tentar consultar movimentações”, em vez de “melhorar permissões”.

## 6. organização e padrões de código

### servidor

- mantenha rotas, esquemas, serviços e persistência em responsabilidades distintas.
- valide dados recebidos pela api.
- centralize regras de negócio no local apropriado, evitando duplicação.
- utilize transações para operações que precisam ser atômicas.
- prefira consultas parametrizadas e recursos do orm.
- trate erros de forma consistente.
- não exponha stack traces, segredos ou detalhes internos em respostas públicas.
- verifique autorização no servidor em todas as operações protegidas.
- preserve o isolamento por empresa e filial.

### interface

- prefira componentes pequenos e reutilizáveis.
- separe estado de interface de regras de domínio.
- mantenha tipos explícitos e evite `any` sem justificativa.
- trate carregamento, erro, sucesso e ausência de resultados.
- associe rótulos a campos e mensagens de validação.
- garanta navegação por teclado e foco visível.
- evite duplicar chamadas e regras de validação sem necessidade.
- não coloque segredos ou credenciais no bundle do navegador.

### banco de dados

- crie migrações versionadas para alterações estruturais.
- revise índices, chaves estrangeiras e restrições.
- considere volume de dados e consultas frequentes.
- evite migrações destrutivas sem plano de transição.
- documente mudanças incompatíveis.
- teste atualização e, quando necessário, reversão em banco descartável.

### documentação

- escreva em português claro.
- atualize os documentos afetados pela mudança.
- inclua exemplos executáveis e indique pré-requisitos.
- identifique claramente o que é implementado, planejado ou experimental.
- não registre dados secretos ou informações pessoais.

## 7. segurança e isolamento empresarial

toda contribuição que envolva dados protegidos deve avaliar:
- autenticação da identidade;
- autorização para a ação específica;
- escopo de empresa e filial;
- validação de identificadores fornecidos pelo cliente;
- exposição indireta por listagens, filtros e exportações;
- registros de auditoria;
- dados incluídos em logs e mensagens de erro.

não confie em identificadores enviados pelo navegador como prova de autorização. o backend deve determinar o escopo permitido com base na identidade autenticada e nas regras do sistema.

para vulnerabilidades, não abra chamado pública com detalhes exploráveis. siga [security.md](security.md).

## 8. testes obrigatórios conforme o escopo

escolha os testes adequados à mudança.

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

os comandos disponíveis podem variar conforme os arquivos de configuração. verifique scripts e dependências antes de executar. se um comando não estiver configurado, informe isso na solicitação de integração em vez de declarar que passou.

### cenários que merecem atenção

- entrada válida e inválida;
- usuário autenticado e não autenticado;
- usuário autorizado e não autorizado;
- acesso entre empresas distintas;
- registro inexistente;
- duplicidade e conflito;
- concorrência e atualização simultânea;
- falha de banco ou serviço externo;
- campos opcionais e limites;
- estados vazios e mensagens de erro;
- navegação por teclado e leitor de tela, quando aplicável.

## 9. padrão de commits

prefira mensagens curtas, em português, com tipo e escopo:

```text
feat(estoque): adicionar consulta de movimentações
fix(financeiro): validar vencimento de lançamento
test(clientes): cobrir isolamento empresarial
docs(api): explicar respostas de erro
refactor(usuarios): separar regra de autenticação
```

cada envio de alteração deve representar uma alteração coerente. evite mensagens vagas como “ajustes”, “mais coisas” ou “final”.

## 10. abrir uma solicitação de integração

antes de abrir a pr:
1. atualize sua ramificação com a versão atual de `main`.
2. revise o diff completo.
3. remova arquivos temporários, logs e segredos.
4. execute testes relevantes.
5. confirme que a documentação está atualizada.
6. verifique se não há alterações sem relação com a proposta.

### modelo de descrição

```markdown
## Objetivo
Explique o problema e o resultado esperado.

## Alterações
- Liste as mudanças principais.

## Como validar
- Informe comandos e passos reproduzíveis.

## Testes executados
- Liste os testes e resultados reais.

## Segurança e dados
- Explique impactos em autenticação, autorização e isolamento.

## Acessibilidade
- Informe verificações relevantes para interface.

## Limitações conhecidas
- Registre o que ainda não foi coberto.

## Issue relacionada
- Referencie a chamado, quando existir.
```

uma solicitação de integração não deve afirmar que testes passaram se eles não foram executados. inclua registros resumidos ou evidências quando isso facilitar a revisão, sem expor informações sensíveis.

## 11. processo de revisão

revisores podem avaliar:
- aderência aos requisitos;
- clareza e simplicidade da solução;
- compatibilidade com arquitetura;
- cobertura e qualidade dos testes;
- segurança e isolamento empresarial;
- acessibilidade e usabilidade;
- impacto no banco e em integrações;
- documentação e operação.

solicitações de alteração devem ser respondidas ponto a ponto. se discordar, apresente justificativa técnica e alternativa. não force a integração de mudanças que ainda tenham bloqueadores relevantes.

## 12. critérios de aceite

uma contribuição pode ser considerada pronta para integração quando:
- atende ao objetivo e aos critérios de aceite;
- não contém segredos ou dados reais;
- respeita padrões e limites arquiteturais;
- inclui testes pertinentes;
- possui documentação atualizada;
- não introduz regressões conhecidas;
- teve os pontos de revisão resolvidos;
- possui verificações automatizadas compatíveis com o escopo.

a aprovação de uma pr não significa que todo o produto esteja pronto para produção.

## 13. alterações que exigem atenção especial

discuta previamente mudanças que:
- alterem autenticação, autorização ou sessões;
- modifiquem isolamento entre empresas;
- removam ou renomeiem campos persistidos;
- alterem contratos públicos da api;
- adicionem dependências importantes;
- modifiquem pipelines de publicação;
- envolvam dados pessoais ou financeiros;
- alterem estratégia de backup ou recuperação.

mudanças incompatíveis devem descrever migração, impacto e plano de retorno.

## 14. conduta e comunicação

todas as pessoas devem seguir o [código de conduta](code_of_conduct.md). mantenha discussões respeitosas, técnicas e objetivas. não publique informações confidenciais em chamados ou solicitação de integraçãos.

## 15. reconhecimento e autoria

preserve avisos de direitos autorais e licenças de dependências. não copie código ou documentação de terceiros sem verificar a licença e atribuir a origem quando necessário. não inclua conteúdo cujo direito de uso não esteja claro.

## 16. dúvidas e suporte

consulte o readme e os documentos do diretório `documentacao/`. para dúvidas gerais, utilize os canais de suporte indicados em [support.md](support.md). para propor uma melhoria, abra uma chamado com contexto suficiente.

obrigado por ajudar a tornar o cs-erp mais confiável, acessível e fácil de manter.
