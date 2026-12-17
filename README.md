# CS-ERP

Sistema ERP web modular para gestão integrada de finanças, estoque, compras, vendas, agricultura, indústria e operações.

> **Estado atual:** fundação técnica do projeto. Os módulos de negócio serão implementados progressivamente, com regras, permissões, testes e migrações próprias.

## Prévia do sistema

A interface atual apresenta o painel inicial do CS-ERP e a organização visual dos módulos previstos.

### Painel desktop

![Painel principal do CS-ERP em desktop](docs/imagens/dashboard-desktop.svg)

### Visualização mobile

![Painel principal do CS-ERP em dispositivos móveis](docs/imagens/dashboard-mobile.svg)

> **Observação:** as imagens representam a interface inicial implementada no frontend. Os cartões de Financeiro, Estoque, Compras e vendas, Agricultura, Indústria e Operações identificam módulos planejados; eles ainda não representam funcionalidades de negócio concluídas.

## Objetivos
- Centralizar cadastros e processos empresariais em uma única plataforma.
- Separar os domínios de negócio em módulos independentes dentro de um monólito modular.
- Manter rastreabilidade de alterações e operações.
- Oferecer API documentada e interface web responsiva.
- Garantir isolamento organizacional e controle de acesso.

## Tecnologias
| Camada | Tecnologia |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy 2, Pydantic |
| Banco de dados | PostgreSQL |
| Migrações | Alembic |
| Frontend | React, TypeScript, Vite |
| Testes | Pytest, Vitest |
| Infraestrutura local | Docker Compose |
| Integração contínua | GitHub Actions |

## Estrutura
```text
cs-erp/
├── backend/
│   ├── app/
│   │   ├── api/              # Rotas e dependências HTTP
│   │   ├── core/             # Configurações, segurança e permissões
│   │   ├── db/               # Sessões e base de dados
│   │   ├── modules/          # Domínios do ERP
│   │   ├── shared/           # Componentes compartilhados
│   │   └── main.py
│   ├── alembic/              # Migrações
│   └── tests/
├── frontend/src/
│   ├── app/                  # Inicialização e rotas
│   ├── components/           # Componentes reutilizáveis
│   ├── features/             # Funcionalidades por domínio
│   ├── layouts/
│   ├── services/
│   ├── styles/
│   └── types/
├── database/
├── deploy/
├── docs/
└── .github/workflows/
```

## Módulos previstos
1. **Cadastros e acesso:** empresas, unidades, usuários, papéis e permissões.
2. **Financeiro:** contas a pagar e receber, caixa, bancos, centros de custo e fluxo de caixa.
3. **Estoque:** produtos, categorias, depósitos, movimentações, inventários e alertas de reposição.
4. **Compras:** fornecedores, cotações, solicitações e pedidos de compra.
5. **Vendas:** clientes, propostas, pedidos, faturamento e devoluções.
6. **Agricultura:** propriedades, talhões, safras, culturas, insumos e atividades de campo.
7. **Indústria:** produtos acabados, estruturas de produto, ordens de produção, consumo e apontamentos.
8. **Operações:** tarefas, equipes, ativos, manutenção e indicadores.
9. **Relatórios:** consultas, indicadores e exportações com permissões.

## Executar localmente
Consulte [Instalação e execução](docs/SETUP.md).

## Documentação
- [Arquitetura](docs/ARCHITECTURE.md)
- [Módulos e escopo funcional](docs/MODULES.md)
- [Modelo de dados](docs/DATABASE.md)
- [Segurança](docs/SECURITY.md)
- [Plano de evolução](docs/ROADMAP.md)
- [Contribuição](CONTRIBUTING.md)

## Princípios
- Código, documentação, commits e Pull Requests em português sempre que aplicável.
- Domínios separados e baixo acoplamento.
- Validação de entrada na API e regras de negócio no backend.
- Migrações versionadas; não alterar banco manualmente.
- Testes para regras críticas e permissões.
- Nunca armazenar segredos no repositório.

## Situação
Este repositório está em fase inicial. Esta etapa estabelece arquitetura e infraestrutura mínima; não representa ainda um ERP funcional completo.
