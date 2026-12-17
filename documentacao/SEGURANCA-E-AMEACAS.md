# engenharia de segurança e análise de ameaças

## 1. objetivo e princípios

definir abordagem de segurança por concepção para identidade, autorização, isolamento multiempresa, proteção de dados, api, persistência, cadeia de dependências e operação. cada controle deve ser classificado conforme evidência verificável no código, configuração e testes.

princípios: menor privilégio; negação por padrão; defesa em profundidade; validação no servidor; isolamento de contexto; proteção de segredos; rastreabilidade; e falha segura.

## 2. ativos a proteger

| ativo | impacto potencial |
|---|---|
| credenciais e tokens | sequestro de identidade |
| dados empresariais | exposição, alteração ou destruição |
| dados financeiros | fraude e inconsistência |
| movimentos de estoque | distorção de saldo |
| configuração e segredos | comprometimento sistêmico |
| logs e auditoria | perda de evidência ou exposição |
| banco de dados | indisponibilidade e corrupção |
| pipeline e artefatos | distribuição de código comprometido |

## 3. modelo de ameaças

a análise deve considerar usuários autenticados maliciosos, usuários de empresas distintas, atacantes externos, credenciais comprometidas, dependências vulneráveis, erros de configuração, automações indevidas e falhas operacionais. para cada ameaça, documentar ativo, vetor, pré-condição, impacto, probabilidade, controle preventivo, controle detectivo, resposta e risco residual.

## 4. superfícies prioritárias

### autenticação
riscos: força bruta, reutilização de credenciais, token roubado, sessão prolongada e enumeração de contas. controles de referência: hash robusto, expiração, política de erro que não revele existência de usuário, limitação de tentativas, revogação de sessão e autenticação multifator quando aprovado.

o repositóriositório registra uso de argon2id e jwt com expiração. isso não implica que refresh token rotativo, autenticação multifator, revogação efetiva ou limitação de requisições estejam concluídos. logout que apenas remove token no cliente não revoga, por si só, token já emitido.

### autorização e idor
risco: manipulação de identificadores para acessar registros de outro usuário, filial ou empresa. controles: autorização por recurso no servidor, consultas limitadas ao contexto autenticado, validação de relacionamentos e testes negativos de acesso cruzado.

### isolamento multiempresa
risco: vazamento por filtro ausente, associação inconsistente ou confiança em company_id fornecido pelo cliente. controles: contexto derivado da identidade, filtros obrigatórios, constraints relacionais, testes entre empresas e revisão de operações crud.

### injeção e validação
risco: sql injection, execução de comandos, manipulação de filtros e payloads excessivos. controles: parâmetros vinculados, validação tipada, allowlists para ordenação dinâmica, limites de tamanho e rejeição de entradas fora do contrato.

### configuração
risco: segredo padrão em produção, cors permissivo, serviço administrativo exposto, debug habilitado ou banco acessível publicamente. controles: configuração por ambiente, validação no startup, https, rede privada, privilégio mínimo e revisão automatizada.

### dependências e cadeia de suprimentos
risco: pacote comprometido, versão vulnerável ou artefato não confiável. controles: dependências declaradas e revisadas, atualização periódica, análise de vulnerabilidade, lockfiles quando aplicável, origem confiável de imagens e permissões mínimas no ci.

### logs e auditoria
risco: vazamento de tokens, senhas ou dados pessoais; adulteração ou acesso indevido a evidências. controles: redaction, acesso restrito, retenção definida, integridade e correlação sem conteúdo sensível.

## 5. matriz inicial

| ameaça | consequência | controle | evidência |
|---|---|---|---|
| acesso cruzado | vazamento de dados | escopo no servidor | testes multiempresa |
| elevação de privilégio | ação indevida | rbac e autorização contextual | testes 401/403 |
| token roubado | sequestro de sessão | expiração e revogação | testes de sessão |
| força bruta | comprometimento de conta | rate limiting | teste de limitação |
| injeção | leitura ou alteração | parâmetros vinculados | testes de entrada |
| segredo exposto | comprometimento sistêmico | gestão de segredos | varredura do repositório |
| falha de migração | indisponibilidade | backup e ensaio | teste de restauração |
| dependência vulnerável | execução indevida | atualização e análise | relatório de dependências |

## 6. requisitos de api segura

autenticar toda rota privada; autorizar ação e recurso; validar tamanho, tipo e estrutura do payload; aplicar paginação e limites; não aceitar campos privilegiados sem política; não retornar stack trace, sql ou caminhos internos; registrar eventos sem dados sensíveis; proteger operações repetíveis contra duplicidade; e aplicar cors restritivo conforme ambiente.

## 7. segredos, dados e interface

segredos devem ser injetados por variáveis protegidas ou serviço especializado. arquivos de exemplo devem conter placeholders. credenciais reais não podem entrar em commits, issues, logs ou capturas. em caso de exposição, revogar ou rotacionar o segredo, identificar uso indevido e registrar incidente.

classificar dados por sensibilidade e finalidade. minimizar coleta, limitar acesso, definir retenção e proteger exportações. ambientes de teste devem utilizar dados sintéticos ou anonimizados.

o interface não é fronteira de confiança. ocultar botões não substitui autorização. evitar renderização de html não confiável e não expor segredos em variáveis públicas de build.

## 8. ci/cd e resposta a incidentes

fluxos automatizados devem utilizar permissões mínimas, fixar ações de terceiros em versões confiáveis, evitar exposição de segredos e separar validação de publicação. artefatos devem ser rastreáveis ao commit.

resposta: registrar alerta e preservar evidências; classificar escopo e impacto; conter o vetor; revogar credenciais comprometidas; corrigir causa raiz; recuperar serviços e dados; comunicar responsáveis conforme obrigação aplicável; e produzir análise pós-incidente.

revisar ameaças diante de novo endpoint, módulo, papel, integração, tipo de dado, mecanismo de autenticação ou alteração de infraestrutura. o risco residual deve ser aceito por responsável identificado.
