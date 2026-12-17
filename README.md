<div align="center">

# cs-erp
### plataforma de gestão empresarial integrada

**arquitetura modular · operações empresariais · controle multiempresa · rastreabilidade · engenharia de software**

[![python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![fastapi](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![react](https://img.shields.io/badge/Interface-React-61DAFB?logo=react&logoColor=20232A)](https://react.dev/)
[![typescript](https://img.shields.io/badge/TypeScript-5.x-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![postgresql](https://img.shields.io/badge/Banco%20de%20dados-PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![license](https://img.shields.io/badge/Status-Em%20desenvolvimento-orange)](#estado-do-projeto)

[visão geral](#visão-geral) · [arquitetura](#arquitetura-de-software) · [módulos](#domínios-e-módulos) · [instalação](#instalação-e-execução) · [interface](#experiência-de-uso-e-animações) · [qualidade](#qualidade-e-testes) · [documentação](#documentação-técnica)

</div>

---

## 1. visão geral

o **cs-erp** é um projeto de plataforma de planejamento de recursos empresariais (*enterprise resource planning — erp*) concebido para centralizar informações, padronizar rotinas administrativas e apoiar processos operacionais em uma estrutura modular. seu propósito é oferecer uma base integrada para gestão de empresas, unidades organizacionais, usuários, cadastros, estoque, compras, vendas, finanças, logística, operações e informações gerenciais.

a solução está organizada como aplicação web, com uma interface construída em react e typescript, uma api http desenvolvida com fastapi e uma camada de persistência relacional baseada em postgresql, sqlalchemy e alembic. a separação entre apresentação, transporte, aplicação, domínio e infraestrutura busca reduzir acoplamento, facilitar manutenção e permitir evolução incremental.

o projeto encontra-se em desenvolvimento. a documentação descreve tanto componentes já presentes no repositório quanto capacidades planejadas. **a existência de uma pasta, especificação, item de menu ou modelo conceitual não significa que o respectivo processo esteja integralmente implementado, integrado, testado ou homologado.** a avaliação de cada capacidade deve considerar o código executável, os contratos da api, as migrações e as evidências automatizadas.

### objetivos de engenharia

- centralizar dados operacionais em uma plataforma com limites dos domínios explícitas.
- preservar integridade referencial e consistência transacional nas operações críticas.
- aplicar autenticação e autorização no servidor, com isolamento entre contextos empresariais.
- manter contratos de api previsíveis, versionáveis e documentados.
- disponibilizar uma interface responsiva, acessível e consistente.
- construir trilhas de auditoria e mecanismos de diagnóstico para operações relevantes.
- automatizar verificações de qualidade e reduzir riscos de regressão.
- evoluir os módulos em entregas pequenas, verificáveis e rastreáveis.

## 2. escopo funcional e ciclo operacional

o fluxo a seguir representa o ciclo empresarial de referência para orientar a arquitetura e a evolução funcional. a cobertura efetiva varia por módulo e deve ser conferida no código.

```mermaid
flowchart TD
    A[Configuração organizacional] --> B[Cadastros mestres]
    B --> C[Planejamento de compras e vendas]
    C --> D[Execução operacional]
    D --> E[Movimentação de estoque e logística]
    E --> F[Registros financeiros]
    F --> G[Consultas e indicadores]
    G --> H[Auditoria e melhoria contínua]
    H -. retroalimentação .-> A
```

### etapas de referência

1. **estrutura organizacional:** empresas, filiais, usuários, papéis e parâmetros.
2. **cadastros mestres:** clientes, fornecedores, produtos, serviços, unidades e depósitos.
3. **planejamento:** solicitações, cotações, pedidos, previsão e programação de atividades.
4. **execução:** recebimentos, separações, movimentações, ordens e apontamentos.
5. **controle:** saldos, pendências, vencimentos, ocorrências e estados transacionais.
6. **análise:** relatórios, indicadores e consultas filtradas por escopo autorizado.
7. **auditoria:** histórico de operações, autoria, contexto, integridade e rastreabilidade.

## 3. arquitetura de software

### 3.1 estilo arquitetural

a direção arquitetural adotada é um **monólito modular**, com interface desacoplada do servidor por contratos http. essa abordagem mantém a complexidade operacional sob controle enquanto as limites dos domínios são consolidadas. a decomposição em microsserviços não deve ocorrer apenas por tendência tecnológica: exige justificativa por escala independente, isolamento de falhas, autonomia de implantação, requisitos regulatórios ou limites organizacionais concretos.

### 3.2 visão lógica

```mermaid
flowchart TB
    U[Usuário] --> WEB[Navegador]
    WEB --> FE[Interface React + TypeScript]
    FE -->|HTTPS / JSON| API[API FastAPI]
    API --> AUTH[Autenticação e autorização]
    API --> APP[Serviços de aplicação]
    APP --> DOM[Domínios de negócio]
    DOM --> ORM[SQLAlchemy]
    ORM --> DB[(PostgreSQL)]
    API --> OBS[Logs e observabilidade]
    DB --> MIG[Alembic - migrações versionadas]
```

### 3.3 camadas e responsabilidades

| camada | responsabilidade técnica | restrição |
|---|---|---|
| apresentação | páginas, componentes, navegação e estados de interface | não é autoridade de autorização |
| transporte | rotas http, schemas, serialização e códigos de resposta | evitar regras complexas de domínio |
| aplicação | orquestração de casos de uso e limites transacionais | não acoplar regra a detalhes http |
| domínio | invariantes, políticas e transições de estado | preservar coesão e independência |
| persistência | mapeamento orm, consultas e transações | respeitar integridade e escopo |
| infraestrutura | configuração, banco e integrações | implementar contratos explícitos |
| transversal | segurança, logs, auditoria e observabilidade | evitar abstrações sem necessidade |

### 3.4 estrutura do repositório

```text
cs-erp/
├── .github/                 # Automação, modelos e governança
├── backend/
│   ├── app/
│   │   ├── api/             # Rotas, schemas e dependências HTTP
│   │   ├── core/            # Configuração e segurança
│   │   ├── db/              # Sessões e base de persistência
│   │   ├── modules/         # Domínios e módulos de negócio
│   │   └── shared/          # Capacidades transversais
│   ├── alembic/             # Histórico de migrações
│   ├── scripts/             # Rotinas administrativas
│   └── tests/               # Testes automatizados
├── frontend/
│   └── src/
│       ├── app/             # Composição da aplicação
│       ├── components/      # Componentes compartilhados
│       ├── features/        # Funcionalidades de interface
│       ├── layouts/         # Estruturas visuais
│       ├── services/        # Comunicação com a API
│       └── styles/          # Sistema visual e animações
├── banco-de-dados/          # Materiais de modelagem e operação
├── documentacao/            # Especificações técnicas
├── implantacao/             # Orientações de ambiente e publicação
├── docker-compose.yml
├── ARCHITECTURE.md
└── README.md
```

a árvore apresenta a organização de referência do repositório. alguns diretórios podem conter apenas documentação ou marcadores de estrutura enquanto aguardam implementação.

## 4. domínios e módulos

| domínio | escopo funcional pretendido | principais responsabilidades |
|---|---|---|
| plataforma | empresas, filiais, usuários e acessos | identidade, contexto organizacional e administração |
| cadastros | clientes, fornecedores e produtos | dados mestres e validações |
| estoque | depósitos, saldos e movimentos | entradas, saídas, ajustes e inventário |
| compras | solicitações, cotações e pedidos | aquisição, aprovação e recebimento |
| vendas | propostas, pedidos e atendimento | ciclo comercial e transições |
| financeiro | contas, títulos e liquidações | obrigações, recebimentos e pagamentos |
| logística | expedição, transporte e entrega | rastreabilidade e ocorrências |
| pessoas | colaboradores, equipes e departamentos | estrutura administrativa |
| operações | ordens, tarefas e ativos | execução e acompanhamento |
| relatórios | consultas e indicadores | consolidação e leitura gerencial |
| integrações | serviços externos e conectores | interoperabilidade controlada |
| governança | políticas e auditoria | controles, evidências e conformidade |

### integração entre domínios

a comunicação deve ocorrer por serviços de aplicação e contratos explícitos. alterações diretas em estruturas privadas de outro módulo aumentam o acoplamento e dificultam a evolução. operações compostas devem declarar o proprietário da transação, as invariantes envolvidas e o comportamento em caso de falha.

mensageria, filas e processamento assíncrono devem ser introduzidos quando houver requisito demonstrável de volume, desacoplamento ou tolerância a falhas. sua adoção exige idempotência, retentativas, observabilidade, versionamento de eventos e estratégia de consistência eventual.

## 5. segurança, identidade e isolamento

a api constitui a fronteira de confiança. a interface pode ocultar ações indisponíveis, mas a autorização definitiva deve ser executada no servidor para cada recurso e operação.

### controles de referência

- autenticação de credenciais e validação de tokens.
- autorização contextual e princípio do menor privilégio.
- isolamento dos registros por empresa e unidade autorizada.
- validação tipada dos dados recebidos.
- proteção de segredos e configuração por ambiente.
- tratamento de erros sem exposição de detalhes internos.
- auditoria de operações administrativas e transacionais relevantes.
- revisão de dependências e permissões de automação.

### isolamento multiempresa

identificadores enviados pelo navegador são parâmetros de entrada, não evidência de autorização. o contexto empresarial deve ser derivado da identidade autenticada e das associações verificadas no servidor. consultas, relacionamentos e operações de escrita precisam respeitar esse escopo. testes negativos entre organizações são indispensáveis para validar a fronteira.

### observação sobre maturidade

o repositório contém mecanismos de autenticação e modelos de plataforma, mas isso não deve ser interpretado como prova de que todos os controles avançados — como mfa, rotação de tokens de renovação, revogação centralizada de sessões, limitação abrangente de requisições e auditoria completa — estejam implementados. consulte [security.md](SECURITY.md) e [documentação de ameaças](documentacao/SEGURANCA-E-AMEACAS.md).

## 6. persistência e integridade dos dados

a camada relacional utiliza postgresql como banco de referência, sqlalchemy para mapeamento e acesso a dados e alembic para versionamento de esquema.

### diretrizes

1. definir chaves primárias, estrangeiras e restrições de unicidade de forma explícita.
2. utilizar tipos decimais para valores financeiros.
3. definir unidade e precisão para quantidades.
4. distinguir datas de competência, vencimento e instantes de auditoria.
5. manter transações com limites claros e rollback consistente.
6. preservar histórico de movimentos financeiros e de estoque.
7. avaliar concorrência em operações que alteram saldos.
8. criar índices a partir de consultas e planos de execução observados.
9. versionar alterações estruturais por migrações revisadas.
10. planejar retenção, cópia de segurança e restauração.

### consistência de estoque e financeiro

movimentações de estoque devem manter rastreabilidade da origem e não podem depender de leitura e gravação desprotegidas em cenários concorrentes. liquidações financeiras devem prevenir baixa duplicada e preservar estornos auditáveis. alterações históricas não devem ser silenciosamente sobrescritas quando um movimento compensatório for necessário.

## 7. experiência de uso e animações

a interface utiliza uma linguagem visual corporativa, com hierarquia tipográfica, navegação lateral, cartões informativos, formulários, tabelas e estados de interação. as animações css complementam a experiência sem substituir feedback textual ou semântico.

### animações aplicadas à interface

- **entrada de conteúdo:** transições discretas de opacidade e deslocamento para áreas de conteúdo.
- **cartões e indicadores:** realce suave ao passar o ponteiro, sem deslocamentos excessivos.
- **botões:** transições de cor, sombra e posição para indicar interação.
- **navegação lateral:** transição de abertura e fechamento no layout móvel.
- **formulários e alertas:** apresentação gradual para tornar mudanças de estado perceptíveis.
- **tabelas:** realce de linha e leitura visual consistente.
- **acesso:** composição visual da tela de autenticação com animações leves.

as animações devem ser curtas, previsíveis e não bloquear a execução de tarefas. a preferência do sistema operacional por movimento reduzido deve ser respeitada por meio de `prefers-reduced-motion`. não utilizar movimento como único meio de comunicar estado, erro ou sucesso. acessibilidade, foco visível e navegação por teclado permanecem requisitos funcionais.

## 8. tecnologias e ferramentas

| componente | tecnologia | finalidade |
|---|---|---|
| servidor | python / fastapi | api e serviços de aplicação |
| persistência | postgresql | banco de dados relacional |
| orm | sqlalchemy | mapeamento e consultas |
| migrações | alembic | evolução versionada do esquema |
| interface | react | composição de interface |
| linguagem da interface | typescript | tipagem estática |
| compilação e desenvolvimento | vite | servidor local e empacotamento |
| ícones | lucide react | iconografia |
| testes da interface | vitest | execução de testes |
| conteinerização | docker / compose | padronização de ambiente |

versões efetivas devem ser verificadas em `pyproject.toml`, `package.json`, lockfiles e arquivos de implantação.

## 9. instalação e execução

### pré-requisitos

- git.
- docker engine e docker compose plugin, para execução conteinerizada.
- node.js compatível com a versão de vite declarada no projeto, caso o frontend seja executado localmente.
- python compatível com as dependências declaradas, caso o backend seja executado localmente.
- acesso ao postgresql utilizado pelo ambiente.

### clonar o repositório

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
```

### configurar variáveis de ambiente

utilize `.env.example` como referência. crie a configuração local sem copiar segredos reais para o controle de versão. revise os valores obrigatórios em `backend/app/core/config.py` e na configuração do compose antes de iniciar os serviços.

```bash
# Linux / macOS
cp .env.example .env
```

no windows, copie o arquivo pelo explorador ou utilize:

```powershell
Copy-Item .env.example .env
```

### executar o banco de dados e a api com docker compose

o compose inicia o postgresql com volume persistente e, após o banco ficar saudável, constrói a api. o comando de inicialização da api aplica automaticamente as migrações alembic antes de iniciar o servidor.

configure a senha local no arquivo `.env` (não envie esse arquivo ao git):

```dotenv
POSTGRES_PASSWORD=defina-uma-senha-local-forte
SECRET_KEY=gere-uma-chave-aleatoria-com-pelo-menos-32-caracteres
```

inicie os serviços:

```bash
docker compose up --build -d
```

acompanhe a inicialização e a aplicação das migrações:

```bash
docker compose logs -f banco api
```

a api ficará disponível em `http://localhost:8000`; a documentação openapi em `http://localhost:8000/docs`. o postgresql será publicado em `localhost:5432` e os dados persistirão no volume docker `cs_erp_data`.

para verificar os serviços:

```bash
docker compose ps
```

para encerrar sem apagar o banco:

```bash
docker compose down
```

**atenção:** `docker compose down -v` remove o volume e apaga os dados persistidos. não utilize essa opção se quiser preservar o banco.

### executar a interface separadamente

```bash
cd frontend
npm install
npm run dev
```

build de produção:

```bash
npm run build
```

testes:

```bash
npm test
```

### executar o backend separadamente

instale as dependências de acordo com as instruções e grupos declarados em `pyproject.toml), configure as variáveis de ambiente e execute a aplicação ASGI conforme a configuração do projeto. Exemplo de inicialização local, a partir do diretório `backend`, quando as dependências estiverem instaladas:

```bash
uvicorn app.main:app --reload
```

ajuste o comando se o módulo asgi ou o ambiente virtual local diferir da configuração acima. não execute migrações em banco compartilhado sem revisar o destino e o plano de reversão.

## 10. api e contratos http

a api deve manter contratos explícitos, schemas de entrada e saída, validação de payload, códigos http coerentes e mensagens de erro estáveis. a documentação openapi gerada pelo fastapi pode auxiliar inspeção e integração quando habilitada na configuração.

### convenções recomendadas

- utilizar métodos http de acordo com a semântica da operação.
- validar autenticação e autorização em cada rota privada.
- aplicar paginação, filtros e limites a listagens.
- evitar expor modelos orm diretamente como contrato público.
- padronizar erros e identificadores de correlação.
- garantir idempotência em operações sujeitas a reenvio.
- versionar mudanças incompatíveis de contrato.

## 11. qualidade e testes

a estratégia de qualidade deve cobrir múltiplas camadas:

| nível | escopo | exemplos |
|---|---|---|
| unidade | regras isoladas | cálculos, validadores e transições |
| integração | serviços e persistência | orm, transações e isolamento |
| api | contratos http | autenticação, payload e respostas |
| interface | componentes e formulários | estados, navegação e acessibilidade |
| ponta a ponta | jornadas completas | fluxos operacionais críticos |
| segurança | ameaças e permissões | idor, acesso cruzado e validação |
| regressão | defeitos corrigidos | casos que não podem voltar a falhar |

### verificações locais

frontend:

```bash
cd frontend
npm test
npm run build
```

backend: consulte as dependências de desenvolvimento e os comandos de teste definidos em `pyproject.toml` e na configuração de ci. execute os testes com banco isolado e compatível com os recursos utilizados.

**não declare uma suíte aprovada sem executá-la.** um build bem-sucedido não comprova segurança, acessibilidade integral, desempenho sob carga ou prontidão de produção.

## 12. observabilidade e operação

a operação deve prever logs estruturados, métricas, verificações de saúde, diagnóstico de dependências, cópia de segurança, restauração e resposta a incidentes. informações sensíveis — senhas, tokens, chaves e dados pessoais desnecessários — não devem ser incluídas em logs.

o repositório documenta rotas de saúde, incluindo `/api/v1/health` e `/api/v1/ready`; a semântica e as dependências efetivamente verificadas devem ser confirmadas no código da versão implantada.

### continuidade

- definir rpo e rto conforme criticidade aprovada.
- monitorar falhas de cópia de segurança.
- executar testes periódicos de restauração.
- manter procedimento de reversão de implantação.
- registrar incidentes e ações corretivas.
- validar integridade dos dados após recuperação.

## 13. acessibilidade, responsividade e movimento

a interface deve manter estrutura semântica, rótulos associados a campos, foco visível, contraste adequado, operação por teclado e comunicação de estados. o layout deve adaptar-se a telas menores sem ocultar informações essenciais ou exigir gestos imprecisos.

animações são recursos de apoio. o conteúdo deve permanecer compreensível quando o movimento estiver desativado. a implementação deve respeitar `prefers-reduced-motion`, evitar flashes e deslocamentos abruptos e não introduzir dependência de movimento para completar uma tarefa.

consulte [accessibility.md](ACCESSIBILITY.md) para os critérios detalhados.

## 14. segurança e tratamento de vulnerabilidades

não publique detalhes exploráveis de vulnerabilidades em issues públicas. utilize o canal privado definido em [security.md](SECURITY.md). segredos expostos devem ser revogados ou rotacionados, e a origem da exposição precisa ser investigada.

mudanças em autenticação, autorização, isolamento multiempresa, dependências, configuração e persistência exigem revisão de segurança proporcional ao risco.

## 15. governança e contribuição

contribuições devem possuir escopo claro, justificativa, critérios de aceite, testes relevantes e documentação atualizada. pull requests devem informar arquivos afetados, migrações, riscos, resultados de verificações e plano de reversão quando necessário.

antes de iniciar uma mudança ampla:
1. consulte as issues e o roadmap.
2. identifique o módulo responsável.
3. verifique contratos e dependências.
4. descreva o comportamento esperado.
5. divida a entrega em etapas revisáveis.
6. implemente testes para fluxos positivos e negativos.
7. atualize documentação e evidências.

## 16. estado do projeto

o cs-erp está em desenvolvimento ativo. a interface e a api possuem funcionalidades iniciais, enquanto diversas áreas permanecem em expansão ou planejamento. não considere o projeto pronto para produção sem homologação funcional, revisão de segurança, testes de integração, validação de desempenho, configuração operacional, política de cópia de segurança e aprovação dos responsáveis.

a maturidade deve ser acompanhada por funcionalidade:

- **implementado:** código executável presente e evidência de teste pertinente.
- **parcial:** parte do fluxo existe, mas há limitações conhecidas.
- **planejado:** requisito ou estrutura documentada sem implementação suficiente.
- **não avaliado:** não há evidência recente para classificar.

## 17. documentação técnica

| documento | descrição |
|---|---|
| [architecture.md](ARCHITECTURE.md) | arquitetura, camadas e limites dos domínios |
| [documentacao/readme.md](documentacao/README.md) | índice da documentação de engenharia |
| [especificação de requisitos](documentacao/ESPECIFICACAO-DE-REQUISITOS.md) | requisitos funcionais e não funcionais |
| [modelo de dados](documentacao/MODELO-DE-DADOS-E-INTEGRIDADE.md) | persistência e integridade |
| [segurança e ameaças](documentacao/SEGURANCA-E-AMEACAS.md) | modelo de ameaças e mitigação |
| [qualidade](documentacao/ESTRATEGIA-DE-QUALIDADE.md) | estratégia de verificação |
| [operação](documentacao/OPERACAO-E-CONTINUIDADE.md) | continuidade e observabilidade |
| [acessibilidade](ACCESSIBILITY.md) | requisitos de interface inclusiva |
| [contribuição](CONTRIBUTING.md) | processo de colaboração |
| [governança](GOVERNANCE.md) | processo de decisão |
| [roadmap](ROADMAP.md) | evolução planejada |
| [segurança](SECURITY.md) | comunicação privada de vulnerabilidades |
| [suporte](SUPPORT.md) | solicitações de ajuda |

## 18. links do projeto

- **repositório:** https://github.com/WendellSantoss/cs-erp
- **issues:** https://github.com/WendellSantoss/cs-erp/issues
- **pull requests:** https://github.com/WendellSantoss/cs-erp/pulls
- **histórico de alterações:** [changelog.md](CHANGELOG.md)
- **plano de evolução:** [roadmap.md](ROADMAP.md)

---

<div align="center">

**cs-erp — engenharia, integração e gestão empresarial.**

documentação sujeita a evolução conforme o código, os requisitos e as decisões técnicas do projeto.

</div>
