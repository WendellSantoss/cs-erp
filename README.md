<div align="center">

# CS-ERP
### Plataforma de Gestão Empresarial Integrada

**Arquitetura modular · Operações empresariais · Controle multiempresa · Rastreabilidade · Engenharia de software**

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/Interface-React-61DAFB?logo=react&logoColor=20232A)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![PostgreSQL](https://img.shields.io/badge/Banco%20de%20dados-PostgreSQL-4169E1?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/Status-Em%20desenvolvimento-orange)](#estado-do-projeto)

[Visão geral](#visão-geral) · [Arquitetura](#arquitetura-de-software) · [Módulos](#domínios-e-módulos) · [Instalação](#instalação-e-execução) · [Interface](#experiência-de-uso-e-animações) · [Qualidade](#qualidade-e-testes) · [Documentação](#documentação-técnica)

</div>

---

## 1. Visão geral

O **CS-ERP** é um projeto de plataforma de planejamento de recursos empresariais (*Enterprise Resource Planning — ERP*) concebido para centralizar informações, padronizar rotinas administrativas e apoiar processos operacionais em uma estrutura modular. Seu propósito é oferecer uma base integrada para gestão de empresas, unidades organizacionais, usuários, cadastros, estoque, compras, vendas, finanças, logística, operações e informações gerenciais.

A solução está organizada como aplicação web, com uma interface construída em React e TypeScript, uma API HTTP desenvolvida com FastAPI e uma camada de persistência relacional baseada em PostgreSQL, SQLAlchemy e Alembic. A separação entre apresentação, transporte, aplicação, domínio e infraestrutura busca reduzir acoplamento, facilitar manutenção e permitir evolução incremental.

O projeto encontra-se em desenvolvimento. A documentação descreve tanto componentes já presentes no repositório quanto capacidades planejadas. **A existência de uma pasta, especificação, item de menu ou modelo conceitual não significa que o respectivo processo esteja integralmente implementado, integrado, testado ou homologado.** A avaliação de cada capacidade deve considerar o código executável, os contratos da API, as migrações e as evidências automatizadas.

### Objetivos de engenharia

- Centralizar dados operacionais em uma plataforma com limites dos domínios explícitas.
- Preservar integridade referencial e consistência transacional nas operações críticas.
- Aplicar autenticação e autorização no servidor, com isolamento entre contextos empresariais.
- Manter contratos de API previsíveis, versionáveis e documentados.
- Disponibilizar uma interface responsiva, acessível e consistente.
- Construir trilhas de auditoria e mecanismos de diagnóstico para operações relevantes.
- Automatizar verificações de qualidade e reduzir riscos de regressão.
- Evoluir os módulos em entregas pequenas, verificáveis e rastreáveis.

## 2. Escopo funcional e ciclo operacional

O fluxo a seguir representa o ciclo empresarial de referência para orientar a arquitetura e a evolução funcional. A cobertura efetiva varia por módulo e deve ser conferida no código.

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

### Etapas de referência

1. **Estrutura organizacional:** empresas, filiais, usuários, papéis e parâmetros.
2. **Cadastros mestres:** clientes, fornecedores, produtos, serviços, unidades e depósitos.
3. **Planejamento:** solicitações, cotações, pedidos, previsão e programação de atividades.
4. **Execução:** recebimentos, separações, movimentações, ordens e apontamentos.
5. **Controle:** saldos, pendências, vencimentos, ocorrências e estados transacionais.
6. **Análise:** relatórios, indicadores e consultas filtradas por escopo autorizado.
7. **Auditoria:** histórico de operações, autoria, contexto, integridade e rastreabilidade.

## 3. Arquitetura de software

### 3.1 Estilo arquitetural

A direção arquitetural adotada é um **monólito modular**, com interface desacoplada do servidor por contratos HTTP. Essa abordagem mantém a complexidade operacional sob controle enquanto as limites dos domínios são consolidadas. A decomposição em microsserviços não deve ocorrer apenas por tendência tecnológica: exige justificativa por escala independente, isolamento de falhas, autonomia de implantação, requisitos regulatórios ou limites organizacionais concretos.

### 3.2 Visão lógica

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

### 3.3 Camadas e responsabilidades

| Camada | Responsabilidade técnica | Restrição |
|---|---|---|
| Apresentação | Páginas, componentes, navegação e estados de interface | Não é autoridade de autorização |
| Transporte | Rotas HTTP, schemas, serialização e códigos de resposta | Evitar regras complexas de domínio |
| Aplicação | Orquestração de casos de uso e limites transacionais | Não acoplar regra a detalhes HTTP |
| Domínio | Invariantes, políticas e transições de estado | Preservar coesão e independência |
| Persistência | Mapeamento ORM, consultas e transações | Respeitar integridade e escopo |
| Infraestrutura | Configuração, banco e integrações | Implementar contratos explícitos |
| Transversal | Segurança, logs, auditoria e observabilidade | Evitar abstrações sem necessidade |

### 3.4 Estrutura do repositório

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

A árvore apresenta a organização de referência do repositório. Alguns diretórios podem conter apenas documentação ou marcadores de estrutura enquanto aguardam implementação.

## 4. Domínios e módulos

| Domínio | Escopo funcional pretendido | Principais responsabilidades |
|---|---|---|
| Plataforma | Empresas, filiais, usuários e acessos | Identidade, contexto organizacional e administração |
| Cadastros | Clientes, fornecedores e produtos | Dados mestres e validações |
| Estoque | Depósitos, saldos e movimentos | Entradas, saídas, ajustes e inventário |
| Compras | Solicitações, cotações e pedidos | Aquisição, aprovação e recebimento |
| Vendas | Propostas, pedidos e atendimento | Ciclo comercial e transições |
| Financeiro | Contas, títulos e liquidações | Obrigações, recebimentos e pagamentos |
| Logística | Expedição, transporte e entrega | Rastreabilidade e ocorrências |
| Pessoas | Colaboradores, equipes e departamentos | Estrutura administrativa |
| Operações | Ordens, tarefas e ativos | Execução e acompanhamento |
| Relatórios | Consultas e indicadores | Consolidação e leitura gerencial |
| Integrações | Serviços externos e conectores | Interoperabilidade controlada |
| Governança | Políticas e auditoria | Controles, evidências e conformidade |

### Integração entre domínios

A comunicação deve ocorrer por serviços de aplicação e contratos explícitos. Alterações diretas em estruturas privadas de outro módulo aumentam o acoplamento e dificultam a evolução. Operações compostas devem declarar o proprietário da transação, as invariantes envolvidas e o comportamento em caso de falha.

Mensageria, filas e processamento assíncrono devem ser introduzidos quando houver requisito demonstrável de volume, desacoplamento ou tolerância a falhas. Sua adoção exige idempotência, retentativas, observabilidade, versionamento de eventos e estratégia de consistência eventual.

## 5. Segurança, identidade e isolamento

A API constitui a fronteira de confiança. A interface pode ocultar ações indisponíveis, mas a autorização definitiva deve ser executada no servidor para cada recurso e operação.

### Controles de referência

- Autenticação de credenciais e validação de tokens.
- Autorização contextual e princípio do menor privilégio.
- Isolamento dos registros por empresa e unidade autorizada.
- Validação tipada dos dados recebidos.
- Proteção de segredos e configuração por ambiente.
- Tratamento de erros sem exposição de detalhes internos.
- Auditoria de operações administrativas e transacionais relevantes.
- Revisão de dependências e permissões de automação.

### Isolamento multiempresa

Identificadores enviados pelo navegador são parâmetros de entrada, não evidência de autorização. O contexto empresarial deve ser derivado da identidade autenticada e das associações verificadas no servidor. Consultas, relacionamentos e operações de escrita precisam respeitar esse escopo. Testes negativos entre organizações são indispensáveis para validar a fronteira.

### Observação sobre maturidade

O repositório contém mecanismos de autenticação e modelos de plataforma, mas isso não deve ser interpretado como prova de que todos os controles avançados — como MFA, rotação de tokens de renovação, revogação centralizada de sessões, limitação abrangente de requisições e auditoria completa — estejam implementados. Consulte [SECURITY.md](SECURITY.md) e [documentação de ameaças](documentacao/SEGURANCA-E-AMEACAS.md).

## 6. Persistência e integridade dos dados

A camada relacional utiliza PostgreSQL como banco de referência, SQLAlchemy para mapeamento e acesso a dados e Alembic para versionamento de esquema.

### Diretrizes

1. Definir chaves primárias, estrangeiras e restrições de unicidade de forma explícita.
2. Utilizar tipos decimais para valores financeiros.
3. Definir unidade e precisão para quantidades.
4. Distinguir datas de competência, vencimento e instantes de auditoria.
5. Manter transações com limites claros e rollback consistente.
6. Preservar histórico de movimentos financeiros e de estoque.
7. Avaliar concorrência em operações que alteram saldos.
8. Criar índices a partir de consultas e planos de execução observados.
9. Versionar alterações estruturais por migrações revisadas.
10. Planejar retenção, cópia de segurança e restauração.

### Consistência de estoque e financeiro

Movimentações de estoque devem manter rastreabilidade da origem e não podem depender de leitura e gravação desprotegidas em cenários concorrentes. Liquidações financeiras devem prevenir baixa duplicada e preservar estornos auditáveis. Alterações históricas não devem ser silenciosamente sobrescritas quando um movimento compensatório for necessário.

## 7. Experiência de uso e animações

A interface utiliza uma linguagem visual corporativa, com hierarquia tipográfica, navegação lateral, cartões informativos, formulários, tabelas e estados de interação. As animações CSS complementam a experiência sem substituir feedback textual ou semântico.

### Animações aplicadas à interface

- **Entrada de conteúdo:** transições discretas de opacidade e deslocamento para áreas de conteúdo.
- **Cartões e indicadores:** realce suave ao passar o ponteiro, sem deslocamentos excessivos.
- **Botões:** transições de cor, sombra e posição para indicar interação.
- **Navegação lateral:** transição de abertura e fechamento no layout móvel.
- **Formulários e alertas:** apresentação gradual para tornar mudanças de estado perceptíveis.
- **Tabelas:** realce de linha e leitura visual consistente.
- **Acesso:** composição visual da tela de autenticação com animações leves.

As animações devem ser curtas, previsíveis e não bloquear a execução de tarefas. A preferência do sistema operacional por movimento reduzido deve ser respeitada por meio de `prefers-reduced-motion`. Não utilizar movimento como único meio de comunicar estado, erro ou sucesso. Acessibilidade, foco visível e navegação por teclado permanecem requisitos funcionais.

## 8. Tecnologias e ferramentas

| Componente | Tecnologia | Finalidade |
|---|---|---|
| Servidor | Python / FastAPI | API e serviços de aplicação |
| Persistência | PostgreSQL | Banco de dados relacional |
| ORM | SQLAlchemy | Mapeamento e consultas |
| Migrações | Alembic | Evolução versionada do esquema |
| Interface | React | Composição de interface |
| Linguagem da interface | TypeScript | Tipagem estática |
| Compilação e desenvolvimento | Vite | Servidor local e empacotamento |
| Ícones | Lucide React | Iconografia |
| Testes da interface | Vitest | Execução de testes |
| Conteinerização | Docker / Compose | Padronização de ambiente |

Versões efetivas devem ser verificadas em `pyproject.toml`, `package.json`, lockfiles e arquivos de implantação.

## 9. Instalação e execução

### Pré-requisitos

- Git.
- Docker Engine e Docker Compose plugin, para execução conteinerizada.
- Node.js compatível com a versão de Vite declarada no projeto, caso o frontend seja executado localmente.
- Python compatível com as dependências declaradas, caso o backend seja executado localmente.
- Acesso ao PostgreSQL utilizado pelo ambiente.

### Clonar o repositório

```bash
git clone https://github.com/WendellSantoss/cs-erp.git
cd cs-erp
```

### Configurar variáveis de ambiente

Utilize `.env.example` como referência. Crie a configuração local sem copiar segredos reais para o controle de versão. Revise os valores obrigatórios em `backend/app/core/config.py` e na configuração do Compose antes de iniciar os serviços.

```bash
# Linux / macOS
cp .env.example .env
```

No Windows, copie o arquivo pelo Explorador ou utilize:

```powershell
Copy-Item .env.example .env
```

### Executar o banco de dados e a API com Docker Compose

O Compose inicia o PostgreSQL com volume persistente e, após o banco ficar saudável, constrói a API. O comando de inicialização da API aplica automaticamente as migrações Alembic antes de iniciar o servidor.

Configure a senha local no arquivo `.env` (não envie esse arquivo ao Git):

```dotenv
POSTGRES_PASSWORD=defina-uma-senha-local-forte
SECRET_KEY=gere-uma-chave-aleatoria-com-pelo-menos-32-caracteres
```

Inicie os serviços:

```bash
docker compose up --build -d
```

Acompanhe a inicialização e a aplicação das migrações:

```bash
docker compose logs -f banco api
```

A API ficará disponível em `http://localhost:8000`; a documentação OpenAPI em `http://localhost:8000/docs`. O PostgreSQL será publicado em `localhost:5432` e os dados persistirão no volume Docker `cs_erp_data`.

Para verificar os serviços:

```bash
docker compose ps
```

Para encerrar sem apagar o banco:

```bash
docker compose down
```

**Atenção:** `docker compose down -v` remove o volume e apaga os dados persistidos. Não utilize essa opção se quiser preservar o banco.

### Executar a interface separadamente

```bash
cd frontend
npm install
npm run dev
```

Build de produção:

```bash
npm run build
```

Testes:

```bash
npm test
```

### Executar o backend separadamente

Instale as dependências de acordo com as instruções e grupos declarados em `pyproject.toml), configure as variáveis de ambiente e execute a aplicação ASGI conforme a configuração do projeto. Exemplo de inicialização local, a partir do diretório `backend`, quando as dependências estiverem instaladas:

```bash
uvicorn app.main:app --reload
```

Ajuste o comando se o módulo ASGI ou o ambiente virtual local diferir da configuração acima. Não execute migrações em banco compartilhado sem revisar o destino e o plano de reversão.

## 10. API e contratos HTTP

A API deve manter contratos explícitos, schemas de entrada e saída, validação de payload, códigos HTTP coerentes e mensagens de erro estáveis. A documentação OpenAPI gerada pelo FastAPI pode auxiliar inspeção e integração quando habilitada na configuração.

### Convenções recomendadas

- Utilizar métodos HTTP de acordo com a semântica da operação.
- Validar autenticação e autorização em cada rota privada.
- Aplicar paginação, filtros e limites a listagens.
- Evitar expor modelos ORM diretamente como contrato público.
- Padronizar erros e identificadores de correlação.
- Garantir idempotência em operações sujeitas a reenvio.
- Versionar mudanças incompatíveis de contrato.

## 11. Qualidade e testes

A estratégia de qualidade deve cobrir múltiplas camadas:

| Nível | Escopo | Exemplos |
|---|---|---|
| Unidade | Regras isoladas | Cálculos, validadores e transições |
| Integração | Serviços e persistência | ORM, transações e isolamento |
| API | Contratos HTTP | Autenticação, payload e respostas |
| Interface | Componentes e formulários | Estados, navegação e acessibilidade |
| Ponta a ponta | Jornadas completas | Fluxos operacionais críticos |
| Segurança | Ameaças e permissões | IDOR, acesso cruzado e validação |
| Regressão | Defeitos corrigidos | Casos que não podem voltar a falhar |

### Verificações locais

Frontend:

```bash
cd frontend
npm test
npm run build
```

Backend: consulte as dependências de desenvolvimento e os comandos de teste definidos em `pyproject.toml` e na configuração de CI. Execute os testes com banco isolado e compatível com os recursos utilizados.

**Não declare uma suíte aprovada sem executá-la.** Um build bem-sucedido não comprova segurança, acessibilidade integral, desempenho sob carga ou prontidão de produção.

## 12. Observabilidade e operação

A operação deve prever logs estruturados, métricas, verificações de saúde, diagnóstico de dependências, cópia de segurança, restauração e resposta a incidentes. Informações sensíveis — senhas, tokens, chaves e dados pessoais desnecessários — não devem ser incluídas em logs.

O repositório documenta rotas de saúde, incluindo `/api/v1/health` e `/api/v1/ready`; a semântica e as dependências efetivamente verificadas devem ser confirmadas no código da versão implantada.

### Continuidade

- Definir RPO e RTO conforme criticidade aprovada.
- Monitorar falhas de cópia de segurança.
- Executar testes periódicos de restauração.
- Manter procedimento de reversão de implantação.
- Registrar incidentes e ações corretivas.
- Validar integridade dos dados após recuperação.

## 13. Acessibilidade, responsividade e movimento

A interface deve manter estrutura semântica, rótulos associados a campos, foco visível, contraste adequado, operação por teclado e comunicação de estados. O layout deve adaptar-se a telas menores sem ocultar informações essenciais ou exigir gestos imprecisos.

Animações são recursos de apoio. O conteúdo deve permanecer compreensível quando o movimento estiver desativado. A implementação deve respeitar `prefers-reduced-motion`, evitar flashes e deslocamentos abruptos e não introduzir dependência de movimento para completar uma tarefa.

Consulte [ACCESSIBILITY.md](ACCESSIBILITY.md) para os critérios detalhados.

## 14. Segurança e tratamento de vulnerabilidades

Não publique detalhes exploráveis de vulnerabilidades em issues públicas. Utilize o canal privado definido em [SECURITY.md](SECURITY.md). Segredos expostos devem ser revogados ou rotacionados, e a origem da exposição precisa ser investigada.

Mudanças em autenticação, autorização, isolamento multiempresa, dependências, configuração e persistência exigem revisão de segurança proporcional ao risco.

## 15. Governança e contribuição

Contribuições devem possuir escopo claro, justificativa, critérios de aceite, testes relevantes e documentação atualizada. Pull requests devem informar arquivos afetados, migrações, riscos, resultados de verificações e plano de reversão quando necessário.

Antes de iniciar uma mudança ampla:
1. Consulte as issues e o roadmap.
2. Identifique o módulo responsável.
3. Verifique contratos e dependências.
4. Descreva o comportamento esperado.
5. Divida a entrega em etapas revisáveis.
6. Implemente testes para fluxos positivos e negativos.
7. Atualize documentação e evidências.

## 16. Estado do projeto

O CS-ERP está em desenvolvimento ativo. A interface e a API possuem funcionalidades iniciais, enquanto diversas áreas permanecem em expansão ou planejamento. Não considere o projeto pronto para produção sem homologação funcional, revisão de segurança, testes de integração, validação de desempenho, configuração operacional, política de cópia de segurança e aprovação dos responsáveis.

A maturidade deve ser acompanhada por funcionalidade:

- **Implementado:** código executável presente e evidência de teste pertinente.
- **Parcial:** parte do fluxo existe, mas há limitações conhecidas.
- **Planejado:** requisito ou estrutura documentada sem implementação suficiente.
- **Não avaliado:** não há evidência recente para classificar.

## 17. Documentação técnica

| Documento | Descrição |
|---|---|
| [ARCHITECTURE.md](ARCHITECTURE.md) | Arquitetura, camadas e limites dos domínios |
| [documentacao/README.md](documentacao/README.md) | Índice da documentação de engenharia |
| [Especificação de requisitos](documentacao/ESPECIFICACAO-DE-REQUISITOS.md) | Requisitos funcionais e não funcionais |
| [Modelo de dados](documentacao/MODELO-DE-DADOS-E-INTEGRIDADE.md) | Persistência e integridade |
| [Segurança e ameaças](documentacao/SEGURANCA-E-AMEACAS.md) | Modelo de ameaças e mitigação |
| [Qualidade](documentacao/ESTRATEGIA-DE-QUALIDADE.md) | Estratégia de verificação |
| [Operação](documentacao/OPERACAO-E-CONTINUIDADE.md) | Continuidade e observabilidade |
| [Acessibilidade](ACCESSIBILITY.md) | Requisitos de interface inclusiva |
| [Contribuição](CONTRIBUTING.md) | Processo de colaboração |
| [Governança](GOVERNANCE.md) | Processo de decisão |
| [Roadmap](ROADMAP.md) | Evolução planejada |
| [Segurança](SECURITY.md) | Comunicação privada de vulnerabilidades |
| [Suporte](SUPPORT.md) | Solicitações de ajuda |

## 18. Links do projeto

- **Repositório:** https://github.com/WendellSantoss/cs-erp
- **Issues:** https://github.com/WendellSantoss/cs-erp/issues
- **Pull requests:** https://github.com/WendellSantoss/cs-erp/pulls
- **Histórico de alterações:** [CHANGELOG.md](CHANGELOG.md)
- **Plano de evolução:** [ROADMAP.md](ROADMAP.md)

---

<div align="center">

**CS-ERP — Engenharia, integração e gestão empresarial.**

Documentação sujeita a evolução conforme o código, os requisitos e as decisões técnicas do projeto.

</div>
