# Guia completo de contribuição — CS-ERP

Obrigado por considerar uma contribuição para o CS-ERP. Este documento apresenta o fluxo recomendado para propor correções, funcionalidades, testes, documentação e melhorias de infraestrutura.

O projeto está em desenvolvimento ativo. Antes de iniciar uma implementação, confira o estado atual do código e das chamados: diretórios e documentos de planejamento não garantem que uma funcionalidade esteja pronta.

## 1. Formas de contribuir

Você pode colaborar de diferentes maneiras:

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

Contribuições pequenas e bem delimitadas são mais fáceis de revisar e integrar.

## 2. Antes de começar

1. Leia o [README](README.md) para compreender o escopo e o estado do sistema.
2. Consulte [ARCHITECTURE.md](ARCHITECTURE.md) e a documentação relacionada ao módulo.
3. Pesquise chamados abertas e solicitação de integraçãos existentes.
4. Verifique se a mudança proposta está alinhada ao roadmap.
5. Para mudanças amplas, abra uma chamado de discussão antes de implementar.
6. Não utilize dados reais de clientes, credenciais ou informações confidenciais em exemplos.

Se não souber onde uma mudança deve ficar, descreva o problema na chamado e peça orientação antes de criar uma nova estrutura.

## 3. Preparação do ambiente

### Requisitos gerais

Consulte o README e os arquivos de configuração para confirmar as versões exigidas. Em geral, o projeto utiliza Python, Node.js, PostgreSQL e ferramentas opcionais de contêiner.

### Obter o código

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
git switch main
git pull origin main
```

### Servidor

```bash
python -m venv .venv
```

Ativação no Linux ou macOS:

```bash
source .venv/bin/activate
```

Ativação no Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências conforme o arquivo de configuração do projeto:

```bash
pip install -e ".[dev]"
```

### Interface

```bash
cd frontend
npm install
```

Utilize os comandos declarados em `frontend/package.json`. Não presuma que um comando existe sem verificar o arquivo.

### Variáveis de ambiente

Crie seu arquivo local a partir do exemplo, quando disponível:

```bash
cp .env.example .env
```

No Windows, copie o arquivo pelo Explorer ou PowerShell. Preencha apenas valores locais e fictícios. Nunca compartilhe seu `.env`.

## 4. Criar uma ramificação

Não desenvolva diretamente em `main`. Atualize a ramificação principal e crie uma ramificação específica:

```bash
git switch main
git pull origin main
git switch -c feature/nome-curto
```

Prefixos recomendados:

| Prefixo | Uso |
|---|---|
| `feature/` | Nova funcionalidade |
| `fix/` | Correção de defeito |
| `docs/` | Documentação |
| `test/` | Testes |
| `refactor/` | Reorganização sem mudança intencional de comportamento |
| `security/` | Correção ou melhoria de segurança |
| `accessibility/` | Acessibilidade |
| `build/` | Dependências e construção |
| `ci/` | Integração contínua |

Use nomes curtos, em minúsculas e separados por hífen.

## 5. Planejamento da alteração

Antes de codificar, escreva:
- problema que será resolvido;
- comportamento atual;
- comportamento esperado;
- pessoas ou módulos afetados;
- regras de negócio envolvidas;
- impacto em banco e integrações;
- riscos de segurança e privacidade;
- critérios objetivos de aceite;
- testes que demonstrarão a conclusão.

Para uma funcionalidade, prefira critérios verificáveis. Exemplo: “um usuário sem permissão de estoque recebe resposta de acesso negado ao tentar consultar movimentações”, em vez de “melhorar permissões”.

## 6. Organização e padrões de código

### Servidor

- Mantenha rotas, esquemas, serviços e persistência em responsabilidades distintas.
- Valide dados recebidos pela API.
- Centralize regras de negócio no local apropriado, evitando duplicação.
- Utilize transações para operações que precisam ser atômicas.
- Prefira consultas parametrizadas e recursos do ORM.
- Trate erros de forma consistente.
- Não exponha stack traces, segredos ou detalhes internos em respostas públicas.
- Verifique autorização no servidor em todas as operações protegidas.
- Preserve o isolamento por empresa e filial.

### Interface

- Prefira componentes pequenos e reutilizáveis.
- Separe estado de interface de regras de domínio.
- Mantenha tipos explícitos e evite `any` sem justificativa.
- Trate carregamento, erro, sucesso e ausência de resultados.
- Associe rótulos a campos e mensagens de validação.
- Garanta navegação por teclado e foco visível.
- Evite duplicar chamadas e regras de validação sem necessidade.
- Não coloque segredos ou credenciais no bundle do navegador.

### Banco de dados

- Crie migrações versionadas para alterações estruturais.
- Revise índices, chaves estrangeiras e restrições.
- Considere volume de dados e consultas frequentes.
- Evite migrações destrutivas sem plano de transição.
- Documente mudanças incompatíveis.
- Teste atualização e, quando necessário, reversão em banco descartável.

### Documentação

- Escreva em português claro.
- Atualize os documentos afetados pela mudança.
- Inclua exemplos executáveis e indique pré-requisitos.
- Identifique claramente o que é implementado, planejado ou experimental.
- Não registre dados secretos ou informações pessoais.

## 7. Segurança e isolamento empresarial

Toda contribuição que envolva dados protegidos deve avaliar:
- autenticação da identidade;
- autorização para a ação específica;
- escopo de empresa e filial;
- validação de identificadores fornecidos pelo cliente;
- exposição indireta por listagens, filtros e exportações;
- registros de auditoria;
- dados incluídos em logs e mensagens de erro.

Não confie em identificadores enviados pelo navegador como prova de autorização. O backend deve determinar o escopo permitido com base na identidade autenticada e nas regras do sistema.

Para vulnerabilidades, não abra chamado pública com detalhes exploráveis. Siga [SECURITY.md](SECURITY.md).

## 8. Testes obrigatórios conforme o escopo

Escolha os testes adequados à mudança.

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

Os comandos disponíveis podem variar conforme os arquivos de configuração. Verifique scripts e dependências antes de executar. Se um comando não estiver configurado, informe isso na solicitação de integração em vez de declarar que passou.

### Cenários que merecem atenção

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

## 9. Padrão de commits

Prefira mensagens curtas, em português, com tipo e escopo:

```text
feat(estoque): adicionar consulta de movimentações
fix(financeiro): validar vencimento de lançamento
test(clientes): cobrir isolamento empresarial
docs(api): explicar respostas de erro
refactor(usuarios): separar regra de autenticação
```

Cada envio de alteração deve representar uma alteração coerente. Evite mensagens vagas como “ajustes”, “mais coisas” ou “final”.

## 10. Abrir uma solicitação de integração

Antes de abrir a PR:
1. Atualize sua ramificação com a versão atual de `main`.
2. Revise o diff completo.
3. Remova arquivos temporários, logs e segredos.
4. Execute testes relevantes.
5. Confirme que a documentação está atualizada.
6. Verifique se não há alterações sem relação com a proposta.

### Modelo de descrição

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

Uma solicitação de integração não deve afirmar que testes passaram se eles não foram executados. Inclua registros resumidos ou evidências quando isso facilitar a revisão, sem expor informações sensíveis.

## 11. Processo de revisão

Revisores podem avaliar:
- aderência aos requisitos;
- clareza e simplicidade da solução;
- compatibilidade com arquitetura;
- cobertura e qualidade dos testes;
- segurança e isolamento empresarial;
- acessibilidade e usabilidade;
- impacto no banco e em integrações;
- documentação e operação.

Solicitações de alteração devem ser respondidas ponto a ponto. Se discordar, apresente justificativa técnica e alternativa. Não force a integração de mudanças que ainda tenham bloqueadores relevantes.

## 12. Critérios de aceite

Uma contribuição pode ser considerada pronta para integração quando:
- atende ao objetivo e aos critérios de aceite;
- não contém segredos ou dados reais;
- respeita padrões e limites arquiteturais;
- inclui testes pertinentes;
- possui documentação atualizada;
- não introduz regressões conhecidas;
- teve os pontos de revisão resolvidos;
- possui verificações automatizadas compatíveis com o escopo.

A aprovação de uma PR não significa que todo o produto esteja pronto para produção.

## 13. Alterações que exigem atenção especial

Discuta previamente mudanças que:
- alterem autenticação, autorização ou sessões;
- modifiquem isolamento entre empresas;
- removam ou renomeiem campos persistidos;
- alterem contratos públicos da API;
- adicionem dependências importantes;
- modifiquem pipelines de publicação;
- envolvam dados pessoais ou financeiros;
- alterem estratégia de backup ou recuperação.

Mudanças incompatíveis devem descrever migração, impacto e plano de retorno.

## 14. Conduta e comunicação

Todas as pessoas devem seguir o [Código de Conduta](CODE_OF_CONDUCT.md). Mantenha discussões respeitosas, técnicas e objetivas. Não publique informações confidenciais em chamados ou solicitação de integraçãos.

## 15. Reconhecimento e autoria

Preserve avisos de direitos autorais e licenças de dependências. Não copie código ou documentação de terceiros sem verificar a licença e atribuir a origem quando necessário. Não inclua conteúdo cujo direito de uso não esteja claro.

## 16. Dúvidas e suporte

Consulte o README e os documentos do diretório `documentacao/`. Para dúvidas gerais, utilize os canais de suporte indicados em [SUPPORT.md](SUPPORT.md). Para propor uma melhoria, abra uma chamado com contexto suficiente.

Obrigado por ajudar a tornar o CS-ERP mais confiável, acessível e fácil de manter.
