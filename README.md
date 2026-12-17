# CS-ERP

Sistema ERP web modular para gestão integrada de finanças, estoque, compras, vendas, agricultura, indústria e operações.

> **Estado atual:** plataforma empresarial inicial implementada. A fundação inclui API, autenticação, gestão de usuários e filiais, isolamento básico por empresa, auditoria inicial e interface administrativa. Os módulos de negócio avançados continuam em desenvolvimento.

## Prévia do sistema

A interface apresenta a área de acesso e o painel administrativo responsivo.

### Painel desktop
![Painel principal do CS-ERP em desktop](docs/imagens/dashboard-desktop.svg)

### Visualização mobile
![Painel principal do CS-ERP em dispositivos móveis](docs/imagens/dashboard-mobile.svg)

> As imagens ilustram o painel inicial. Os cartões de Financeiro, Estoque, Compras e vendas, Agricultura, Indústria e Operações são módulos previstos, não funcionalidades completas.

## Funcionalidades implementadas nesta etapa
- Autenticação por e-mail e senha com hash Argon2id.
- Tokens JWT com expiração configurável.
- Consulta do usuário autenticado e da empresa atual.
- Cadastro e listagem de usuários por empresa.
- Cadastro e listagem de filiais por empresa.
- Papéis iniciais de administrador e operador.
- Verificação de permissões no backend.
- Registro inicial de auditoria para login e cadastros.
- Interface web com login, painel, usuários, filiais e catálogo de módulos.
- Inicialização controlada da primeira empresa e administrador por comando administrativo.

## Tecnologias
| Camada | Tecnologia |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy 2, Pydantic |
| Segurança | Argon2id, JWT |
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
│   │   ├── api/routes/       # Autenticação, plataforma e saúde
│   │   ├── core/             # Configuração, segurança e dependências
│   │   ├── db/               # Base e sessões
│   │   └── modules/platform/ # Empresas, filiais, usuários, papéis e auditoria
│   ├── alembic/              # Migrações versionadas
│   ├── scripts/              # Comandos administrativos
│   └── tests/
├── frontend/src/
│   ├── app/                  # Interface e navegação
│   ├── services/             # Cliente HTTP e sessão
│   └── styles/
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

## Instalação
Consulte [Instalação e execução](docs/SETUP.md).

## Documentação
- [Arquitetura](docs/ARCHITECTURE.md)
- [Plataforma empresarial e endpoints](docs/PLATAFORMA.md)
- [Módulos e escopo funcional](docs/MODULES.md)
- [Modelo de dados](docs/DATABASE.md)
- [Segurança](docs/SECURITY.md)
- [Plano de evolução](docs/ROADMAP.md)
- [Contribuição](CONTRIBUTING.md)

## Limitações conhecidas
Esta entrega não é um ERP completo nem está pronta para produção. A autenticação ainda não tem refresh token rotativo, revogação server-side, MFA ou recuperação de senha. Os módulos financeiro, estoque, compras, vendas, agricultura, indústria e operações ainda precisam de implementação funcional, migrações, regras de negócio, telas e testes específicos.
