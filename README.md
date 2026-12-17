# CS-ERP — Sistema de Gestão Empresarial

[![Integração contínua](https://github.com/WendellSantoss/cs-erp/actions/workflows/ci.yml/badge.svg)](https://github.com/WendellSantoss/cs-erp/actions/workflows/ci.yml)

O **CS-ERP** é uma plataforma web modular para centralizar cadastros, operações e informações administrativas. A solução utiliza Python/FastAPI no backend, React/TypeScript no frontend e banco relacional PostgreSQL.

> **Estado do projeto: desenvolvimento ativo.** O repositório contém uma base funcional de plataforma, autenticação, cadastros empresariais, estoque e uma primeira área financeira. A cobertura funcional ainda é parcial. O sistema não deve ser considerado pronto para produção nem certificado.

## Índice
- [Visão geral](#visão-geral)
- [Demonstração](#demonstração)
- [Funcionalidades existentes](#funcionalidades-existentes)
- [Módulos planejados](#módulos-planejados)
- [Arquitetura](#arquitetura)
- [Tecnologias](#tecnologias)
- [Estrutura](#estrutura-do-repositório)
- [Instalação](#instalação-rápida)
- [Configuração](#configuração)
- [Execução](#execução-em-desenvolvimento)
- [Testes](#testes-e-qualidade)
- [API](#api-e-verificações)
- [Segurança](#segurança)
- [Banco de dados](#banco-de-dados-e-backups)
- [Implantação](#implantação)
- [Contribuição](#contribuição)
- [Roadmap](#roadmap)
- [Documentação](#documentação)
- [Licença](#licença)


## Documentos principais

- [Arquitetura](ARCHITECTURE.md)
- [Plano de evolução](ROADMAP.md)
- [Histórico de alterações](CHANGELOG.md)
- [Suporte](SUPPORT.md)
- [Governança](GOVERNANCE.md)
- [Acessibilidade](ACCESSIBILITY.md)
- [Como contribuir](CONTRIBUTING.md)
- [Código de conduta](CODE_OF_CONDUCT.md)
- [Segurança](SECURITY.md)

## Visão geral

O objetivo é organizar processos empresariais em domínios independentes, mantendo identidade, autorização, auditoria e persistência compartilhadas. A estratégia inicial é um **monólito modular**, com implantação simples e limites explícitos entre os módulos, evitando a complexidade prematura de serviços distribuídos.

### Princípios do projeto
1. Integridade dos dados e transações para operações críticas.
2. Isolamento empresarial: cada usuário acessa somente os dados autorizados.
3. Segurança no servidor, validação de entradas e proteção de segredos.
4. Rastreabilidade de ações administrativas e operações relevantes.
5. Evolução incremental, acompanhada de testes e documentação.
6. Interface consistente e componentes reutilizáveis.

## Demonstração

As imagens ilustram a proposta visual do painel inicial e não representam todas as telas planejadas.

### Painel desktop
![Painel do CS-ERP em computador](documentacao/imagens/painel-computador.svg)

### Painel móvel
![Painel do CS-ERP em dispositivo móvel](documentacao/imagens/painel-celular.svg)

## Funcionalidades existentes

A lista descreve a base presente no repositório; não é uma declaração de prontidão operacional.

### Plataforma e identidade
- Autenticação por e-mail e senha com hash baseado em Argon2.
- Emissão e validação de tokens JWT com expiração configurável.
- Consulta da identidade autenticada e empresa associada.
- Cadastro e consulta de usuários e filiais no escopo empresarial.
- Papéis iniciais e verificações de autorização no backend.
- Registro inicial de eventos de auditoria.

### Cadastros e estoque
- Cadastro e consulta de clientes e fornecedores.
- Cadastro e consulta de produtos e depósitos.
- Registro de movimentos de estoque: entradas, saídas e ajustes.
- Consulta de saldo e validação para impedir saída acima do saldo disponível.

### Financeiro inicial
- Estrutura inicial para lançamentos financeiros.
- Consulta individual de lançamento com verificação do escopo empresarial.
- Testes automatizados adicionados para consulta e isolamento.

### Interface e operação
- Aplicação web React com TypeScript e Vite.
- Painel inicial responsivo e área de autenticação.
- Docker Compose para ambiente local.
- Migrações de banco gerenciadas pelo Alembic.
- Workflows de integração contínua e publicação no GitHub Actions.

## Módulos planejados

A presença de uma pasta, issue ou item no roadmap não significa que o módulo esteja implementado.

| Domínio | Escopo previsto |
|---|---|
| Plataforma | Empresas, filiais, usuários, papéis, permissões e auditoria |
| Cadastros | Clientes, fornecedores, produtos, serviços e categorias |
| Estoque | Depósitos, saldos, movimentações, inventários e transferências |
| Compras | Solicitações, cotações, pedidos, recebimento e devoluções |
| Vendas | Oportunidades, propostas, pedidos, faturamento e devoluções |
| Financeiro | Contas a pagar/receber, caixa, bancos, conciliação e fluxo de caixa |
| Fiscal | Documentos fiscais, regras tributárias e integrações |
| Agricultura | Propriedades, talhões, safras, culturas e insumos |
| Indústria | Estruturas de produto, ordens e apontamentos de produção |
| Operações | Equipes, ativos, manutenção, tarefas e ordens de serviço |
| Logística | Expedição, transporte, roteirização e entregas |
| Pessoas | Colaboradores, departamentos e rotinas administrativas |
| Relatórios | Indicadores, consultas gerenciais e exportações |
| Administração | Parâmetros, integrações, notificações e configurações por empresa |

## Arquitetura

```text
Navegador
   |
Frontend React + TypeScript
   | HTTP / JSON
API FastAPI
   +-- Identidade e autorização
   +-- Rotas e contratos HTTP
   +-- Módulos de domínio
   +-- Serviços compartilhados
   |
SQLAlchemy
   |
PostgreSQL
```

### Responsabilidades
- **Apresentação:** páginas, componentes, formulários e navegação.
- **API:** rotas, contratos, códigos HTTP e autenticação.
- **Aplicação e domínio:** casos de uso, políticas e regras empresariais.
- **Persistência:** modelos, sessões, transações e migrações.
- **Operação:** configuração, logs, contêineres e automação.

As regras de negócio e permissões devem ser verificadas no backend. Ocultar uma ação no frontend não constitui controle de segurança.

## Tecnologias

| Área | Tecnologia |
|---|---|
| Backend | Python 3.12+, FastAPI, Pydantic |
| Persistência | SQLAlchemy 2, PostgreSQL |
| Migrações | Alembic |
| Segurança | JWT, Argon2 |
| Frontend | React 18, TypeScript, Vite |
| Testes | Pytest, Vitest |
| Infraestrutura | Docker, Docker Compose |
| Automação | GitHub Actions |

## Estrutura do repositório

```text
cs-erp/
├── .github/                  # Modelos e automações
├── backend/
│   ├── app/
│   │   ├── api/routes/       # Endpoints HTTP
│   │   ├── core/             # Configuração e segurança
│   │   ├── db/               # Base e sessões
│   │   ├── modules/          # Domínios empresariais
│   │   └── shared/           # Recursos compartilhados
│   ├── alembic/              # Migrações
│   ├── scripts/              # Rotinas administrativas
│   └── tests/                # Testes automatizados
├── frontend/src/             # Aplicação React
├── banco-de-dados/           # Documentação do banco
├── documentacao/             # Documentação técnica
├── implantacao/              # Orientações operacionais
├── docker-compose.yml
├── pyproject.toml
├── README.md
└── SECURITY.md
```

## Pré-requisitos

- Git.
- Python 3.12 ou superior.
- Node.js e npm compatíveis com a versão do Vite.
- Docker e Docker Compose (opcionais).
- PostgreSQL, caso não utilize o ambiente local em contêineres.

## Instalação rápida

Clone o projeto:

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
cp .env.example .env
```

Revise as variáveis do arquivo de ambiente antes de iniciar. Para ambiente local com Docker Compose:

```bash
docker compose up --build
```

Consulte os logs e o arquivo docker-compose.yml para confirmar portas e serviços efetivamente iniciados. Para instalação manual, siga [Instalação e execução](documentacao/INSTALACAO-E-EXECUCAO.md).

## Configuração

As configurações do backend são carregadas por variáveis de ambiente e pelo arquivo .env. Entre as principais estão:

| Variável | Finalidade | Cuidados |
|---|---|---|
| APP_ENV | Ambiente de execução | Diferenciar desenvolvimento, teste e produção |
| DATABASE_URL | Conexão com o banco | Usar credenciais próprias por ambiente |
| SECRET_KEY | Assinatura de tokens | Segredo forte, exclusivo e fora do Git |
| JWT_ALGORITHM | Algoritmo JWT | Deve corresponder à configuração validada |
| ACCESS_TOKEN_MINUTES | Duração do token | Definir expiração compatível com o risco |
| CORS_ORIGINS | Origens permitidas | Informar somente origens confiáveis |

Confira os nomes efetivamente suportados em backend/app/core/config.py e .env.example. Não publique segredos em documentação, issues, logs ou commits.

## Execução em desenvolvimento

### Backend

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --app-dir backend --reload
```

No Windows PowerShell, ative o ambiente com:

```powershell
.venv\Scripts\Activate.ps1
```

### Frontend

Em outro terminal:

```bash
cd frontend
npm install
npm run dev
```

Confirme os endereços locais na saída do Vite e nas configurações da API.

## Testes e qualidade

Backend, na raiz do repositório:

```bash
pytest
ruff check backend
```

Frontend, dentro de frontend:

```bash
npm install
npm test
npm run build
```

Execute os testes após alterações relevantes e registre os resultados reais. Não declare uma suíte aprovada sem executar os comandos e conferir a saída. Consulte [Guia de testes](documentacao/GUIA-DE-TESTES.md).

## API e verificações

A API utiliza o prefixo versionado /api/v1. A documentação interativa do FastAPI pode estar disponível em /docs no ambiente local, conforme a configuração da aplicação.

- GET /api/v1/health: verifica se o processo da API responde.
- GET /api/v1/ready: verifica a disponibilidade da dependência de banco.

O endpoint de prontidão pode retornar HTTP 503 quando o banco não estiver acessível. Isso não substitui monitoramento, alertas ou testes de recuperação.

## Segurança

A segurança depende do código e da operação. Existem controles iniciais, mas ainda há itens pendentes, como revogação efetiva de sessões, MFA, recuperação de senha, limitação de tentativas e revisão independente.

- Leia a [Política de segurança](SECURITY.md).
- Consulte o [guia técnico de segurança](documentacao/SEGURANCA.md).
- Não abra issues públicas com detalhes exploráveis de vulnerabilidades.
- Nunca envie credenciais, tokens ou dados pessoais ao repositório.

## Banco de dados e backups

As alterações estruturais devem ser realizadas por migrações Alembic versionadas. Antes de uma atualização relevante:

1. Confirme o ambiente e o banco de destino.
2. Gere backup consistente.
3. Revise a migração e seus efeitos.
4. Teste a atualização em ambiente isolado.
5. Verifique integridade e comportamento da aplicação.
6. Mantenha procedimento de restauração disponível.

Consulte [Banco de dados](documentacao/BANCO-DE-DADOS.md) e [Rotina de backup](documentacao/ROTINA-DE-BACKUP.md).

## Implantação

A implantação real exige revisão específica do ambiente. No mínimo:
- Segredos fortes, exclusivos e fora do código.
- PostgreSQL com acesso restrito e backup testado.
- HTTPS e proxy reverso configurado.
- CORS restrito às origens autorizadas.
- Migrações revisadas e aplicadas de forma controlada.
- Logs sem segredos e com retenção definida.
- Monitoramento de erros, disponibilidade e recursos.
- Plano de recuperação e rollback.
- Testes de carga, autorização e isolamento empresarial.

Consulte [Implantação](implantacao/LEIA-ME.md) e [Operação e monitoramento](documentacao/OPERACAO-E-MONITORAMENTO.md).

## Contribuição

1. Consulte as issues e o roadmap.
2. Descreva o problema antes de mudanças grandes.
3. Crie uma branch específica.
4. Preserve os limites entre módulos.
5. Inclua testes e documentação.
6. Execute as verificações aplicáveis.
7. Abra pull request com escopo, motivação, evidências e limitações.

Leia [Como contribuir](COMO-CONTRIBUIR.md) e utilize os modelos em .github/.

## Roadmap

- [ ] Completar autenticação, sessões e recuperação de conta.
- [ ] Ampliar permissões granulares e auditoria.
- [ ] Completar telas e fluxos de cadastros e estoque.
- [ ] Implementar compras e recebimento.
- [ ] Ampliar vendas e faturamento.
- [ ] Expandir contas a pagar/receber e conciliação.
- [ ] Implementar agricultura, indústria e operações.
- [ ] Criar relatórios e indicadores com controle de acesso.
- [ ] Ampliar testes PostgreSQL, concorrência e isolamento.
- [ ] Realizar revisão de segurança e testes de carga.
- [ ] Definir critérios verificáveis de prontidão para produção.

Acompanhe o andamento nas [issues do repositório](https://github.com/WendellSantoss/cs-erp/issues).

## Documentação

| Documento | Conteúdo |
|---|---|
| [Instalação](documentacao/INSTALACAO-E-EXECUCAO.md) | Ambiente local e comandos |
| [Arquitetura](documentacao/ARQUITETURA.md) | Organização técnica |
| [Plataforma](documentacao/PLATAFORMA.md) | Identidade e cadastros |
| [Módulos](documentacao/MODULOS.md) | Escopo funcional |
| [Banco de dados](documentacao/BANCO-DE-DADOS.md) | Persistência e migrações |
| [Segurança](documentacao/SEGURANCA.md) | Controles e pendências |
| [Política de segurança](SECURITY.md) | Relato privado e divulgação responsável |
| [Controles de acesso](documentacao/CONTROLES-DE-ACESSO.md) | Matriz de referência e isolamento empresarial |
| [Resposta a incidentes](documentacao/RESPOSTA-A-INCIDENTES.md) | Identificação, contenção e recuperação |
| [Implantação segura](documentacao/IMPLANTACAO-SEGURA.md) | Checklist de preparação e aprovação |
| [Operação](documentacao/OPERACAO-E-MONITORAMENTO.md) | Saúde e diagnóstico |
| [Padrões de API](documentacao/PADROES-DE-API.md) | Contratos HTTP |
| [Backup](documentacao/ROTINA-DE-BACKUP.md) | Proteção e restauração |
| [Testes](documentacao/GUIA-DE-TESTES.md) | Verificações automatizadas |
| [Plano de evolução](documentacao/PLANO-DE-EVOLUCAO.md) | Próximas entregas |
| [Histórico](HISTORICO-DE-ALTERACOES.md) | Registro de versões |
| [Contribuição](COMO-CONTRIBUIR.md) | Fluxo de colaboração |

## Releases e imagens

O repositório possui workflows para construção/publicação de imagens no GitHub Container Registry e geração de releases por tags. Consulte [Lançamentos e pacotes](documentacao/LANCAMENTOS-E-PACOTES.md), [Releases](https://github.com/WendellSantoss/cs-erp/releases) e [Packages](https://github.com/users/WendellSantoss/packages?repo_name=cs-erp). A publicação depende da execução bem-sucedida dos workflows e das permissões do repositório.

## Licença

A licença do projeto ainda precisa ser definida formalmente. Até que um arquivo de licença seja adicionado, não presuma autorização para redistribuir, modificar ou utilizar o código fora dos direitos concedidos pela legislação aplicável.
