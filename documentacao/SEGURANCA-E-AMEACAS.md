# Engenharia de Segurança e Análise de Ameaças

## 1. Objetivo e princípios

Definir abordagem de segurança por concepção para identidade, autorização, isolamento multiempresa, proteção de dados, API, persistência, cadeia de dependências e operação. Cada controle deve ser classificado conforme evidência verificável no código, configuração e testes.

Princípios: menor privilégio; negação por padrão; defesa em profundidade; validação no servidor; isolamento de contexto; proteção de segredos; rastreabilidade; e falha segura.

## 2. Ativos a proteger

| Ativo | Impacto potencial |
|---|---|
| Credenciais e tokens | Sequestro de identidade |
| Dados empresariais | Exposição, alteração ou destruição |
| Dados financeiros | Fraude e inconsistência |
| Movimentos de estoque | Distorção de saldo |
| Configuração e segredos | Comprometimento sistêmico |
| Logs e auditoria | Perda de evidência ou exposição |
| Banco de dados | Indisponibilidade e corrupção |
| Pipeline e artefatos | Distribuição de código comprometido |

## 3. Modelo de ameaças

A análise deve considerar usuários autenticados maliciosos, usuários de empresas distintas, atacantes externos, credenciais comprometidas, dependências vulneráveis, erros de configuração, automações indevidas e falhas operacionais. Para cada ameaça, documentar ativo, vetor, pré-condição, impacto, probabilidade, controle preventivo, controle detectivo, resposta e risco residual.

## 4. Superfícies prioritárias

### Autenticação
Riscos: força bruta, reutilização de credenciais, token roubado, sessão prolongada e enumeração de contas. Controles de referência: hash robusto, expiração, política de erro que não revele existência de usuário, limitação de tentativas, revogação de sessão e autenticação multifator quando aprovado.

O repositóriositório registra uso de Argon2id e JWT com expiração. Isso não implica que refresh token rotativo, autenticação multifator, revogação efetiva ou limitação de requisições estejam concluídos. Logout que apenas remove token no cliente não revoga, por si só, token já emitido.

### Autorização e IDOR
Risco: manipulação de identificadores para acessar registros de outro usuário, filial ou empresa. Controles: autorização por recurso no servidor, consultas limitadas ao contexto autenticado, validação de relacionamentos e testes negativos de acesso cruzado.

### Isolamento multiempresa
Risco: vazamento por filtro ausente, associação inconsistente ou confiança em company_id fornecido pelo cliente. Controles: contexto derivado da identidade, filtros obrigatórios, constraints relacionais, testes entre empresas e revisão de operações CRUD.

### Injeção e validação
Risco: SQL injection, execução de comandos, manipulação de filtros e payloads excessivos. Controles: parâmetros vinculados, validação tipada, allowlists para ordenação dinâmica, limites de tamanho e rejeição de entradas fora do contrato.

### Configuração
Risco: segredo padrão em produção, CORS permissivo, serviço administrativo exposto, debug habilitado ou banco acessível publicamente. Controles: configuração por ambiente, validação no startup, HTTPS, rede privada, privilégio mínimo e revisão automatizada.

### Dependências e cadeia de suprimentos
Risco: pacote comprometido, versão vulnerável ou artefato não confiável. Controles: dependências declaradas e revisadas, atualização periódica, análise de vulnerabilidade, lockfiles quando aplicável, origem confiável de imagens e permissões mínimas no CI.

### Logs e auditoria
Risco: vazamento de tokens, senhas ou dados pessoais; adulteração ou acesso indevido a evidências. Controles: redaction, acesso restrito, retenção definida, integridade e correlação sem conteúdo sensível.

## 5. Matriz inicial

| Ameaça | Consequência | Controle | Evidência |
|---|---|---|---|
| Acesso cruzado | Vazamento de dados | Escopo no servidor | Testes multiempresa |
| Elevação de privilégio | Ação indevida | RBAC e autorização contextual | Testes 401/403 |
| Token roubado | Sequestro de sessão | Expiração e revogação | Testes de sessão |
| Força bruta | Comprometimento de conta | Rate limiting | Teste de limitação |
| Injeção | Leitura ou alteração | Parâmetros vinculados | Testes de entrada |
| Segredo exposto | Comprometimento sistêmico | Gestão de segredos | Varredura do repositório |
| Falha de migração | Indisponibilidade | Backup e ensaio | Teste de restauração |
| Dependência vulnerável | Execução indevida | Atualização e análise | Relatório de dependências |

## 6. Requisitos de API segura

Autenticar toda rota privada; autorizar ação e recurso; validar tamanho, tipo e estrutura do payload; aplicar paginação e limites; não aceitar campos privilegiados sem política; não retornar stack trace, SQL ou caminhos internos; registrar eventos sem dados sensíveis; proteger operações repetíveis contra duplicidade; e aplicar CORS restritivo conforme ambiente.

## 7. Segredos, dados e interface

Segredos devem ser injetados por variáveis protegidas ou serviço especializado. Arquivos de exemplo devem conter placeholders. Credenciais reais não podem entrar em commits, issues, logs ou capturas. Em caso de exposição, revogar ou rotacionar o segredo, identificar uso indevido e registrar incidente.

Classificar dados por sensibilidade e finalidade. Minimizar coleta, limitar acesso, definir retenção e proteger exportações. Ambientes de teste devem utilizar dados sintéticos ou anonimizados.

O interface não é fronteira de confiança. Ocultar botões não substitui autorização. Evitar renderização de HTML não confiável e não expor segredos em variáveis públicas de build.

## 8. CI/CD e resposta a incidentes

Fluxos automatizados devem utilizar permissões mínimas, fixar ações de terceiros em versões confiáveis, evitar exposição de segredos e separar validação de publicação. Artefatos devem ser rastreáveis ao commit.

Resposta: registrar alerta e preservar evidências; classificar escopo e impacto; conter o vetor; revogar credenciais comprometidas; corrigir causa raiz; recuperar serviços e dados; comunicar responsáveis conforme obrigação aplicável; e produzir análise pós-incidente.

Revisar ameaças diante de novo endpoint, módulo, papel, integração, tipo de dado, mecanismo de autenticação ou alteração de infraestrutura. O risco residual deve ser aceito por responsável identificado.
