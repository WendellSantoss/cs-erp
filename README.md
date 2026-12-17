# CS-ERP

Sistema ERP web modular para gestão integrada de finanças, estoque, compras, vendas, agricultura, indústria e operações.

> **Estado atual:** plataforma empresarial e primeira camada de cadastros/estoque implementadas. O sistema já possui autenticação, usuários, filiais, cadastros-base e movimentações de estoque via API. As interfaces de gestão comercial e estoque e os demais módulos de negócio continuam em evolução.

## Prévia do sistema
A interface apresenta a área de acesso e o painel administrativo responsivo.

### Painel desktop
![Painel principal do CS-ERP em desktop](docs/imagens/dashboard-desktop.svg)

### Visualização mobile
![Painel principal do CS-ERP em dispositivos móveis](docs/imagens/dashboard-mobile.svg)

> As imagens ilustram o painel inicial. Os cartões dos módulos ainda não representam todas as telas operacionais previstas.

## Funcionalidades implementadas
- Autenticação por e-mail e senha com Argon2id e JWT.
- Consulta do usuário autenticado e da empresa atual.
- Cadastro e listagem de usuários e filiais por empresa.
- Papéis iniciais e autorização no backend.
- Auditoria inicial de login e cadastros.
- Cadastro e listagem de clientes e fornecedores.
- Cadastro e listagem de produtos e depósitos.
- Livro de movimentos de estoque com entradas, saídas, ajustes e consulta de saldo.
- Validação de saldo para impedir saídas superiores ao estoque disponível.
- Interface web com login, painel, usuários, filiais e catálogo de módulos.
- Comando administrativo para criar a primeira empresa e seu administrador.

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
│   │   ├── api/routes/          # Saúde, autenticação, plataforma e cadastros
│   │   ├── core/                # Configuração, segurança e dependências
│   │   ├── db/                  # Base e sessões
│   │   └── modules/
│   │       ├── platform/        # Empresas, filiais, usuários e auditoria
│   │       └── business/        # Clientes, fornecedores, produtos e estoque
│   ├── alembic/                 # Migrações versionadas
│   ├── scripts/                 # Comandos administrativos
│   └── tests/
├── frontend/src/
│   ├── app/
│   ├── services/
│   └── styles/
├── database/
├── deploy/
├── docs/
└── .github/workflows/
```

## Próximos módulos
1. Compras: solicitações, cotações, pedidos e recebimento.
2. Vendas: propostas, pedidos, faturamento e devoluções.
3. Financeiro: contas a pagar/receber, caixa, bancos e conciliação.
4. Agricultura: propriedades, talhões, safras, culturas e insumos.
5. Indústria: estruturas de produto, ordens e apontamentos de produção.
6. Operações: equipes, ativos, manutenção e tarefas.
7. Relatórios e indicadores com controle de acesso.

## Instalação e documentação
- [Instalação e execução](docs/SETUP.md)
- [Arquitetura](docs/ARCHITECTURE.md)
- [Plataforma, cadastros e endpoints](docs/PLATAFORMA.md)
- [Módulos e escopo funcional](docs/MODULES.md)
- [Modelo de dados](docs/DATABASE.md)
- [Segurança](docs/SECURITY.md)
- [Plano de evolução](docs/ROADMAP.md)
- [Contribuição](CONTRIBUTING.md)

## Limitações conhecidas
Esta entrega não é um ERP completo nem está pronta para produção. A autenticação ainda não tem refresh token rotativo, revogação server-side, MFA ou recuperação de senha. O controle de estoque precisa de testes PostgreSQL, concorrência e otimização para alto volume. As telas completas de cadastros e estoque e os módulos de compras, vendas, financeiro, agricultura, indústria e operações ainda precisam ser desenvolvidos.
