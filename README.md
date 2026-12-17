# CS-ERP

Sistema ERP web modular para gestão integrada de finanças, estoque, compras, vendas, agricultura, indústria e operações.

> **Estado atual:** plataforma empresarial e primeira camada de cadastros/estoque implementadas. O sistema já possui autenticação, usuários, filiais, cadastros-base e movimentações de estoque via API. As interfaces de gestão comercial e estoque e os demais módulos de negócio continuam em evolução.

## Prévia do sistema
A interface apresenta a área de acesso e o painel administrativo responsivo.

### Painel desktop
![Painel principal do CS-ERP em desktop](documentacao/imagens/painel-computador.svg)

### Visualização mobile
![Painel principal do CS-ERP em dispositivos móveis](documentacao/imagens/painel-celular.svg)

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
│   │   ├── api/routes/
│   │   ├── core/
│   │   ├── db/
│   │   └── modules/
│   ├── alembic/
│   ├── scripts/
│   └── tests/
├── frontend/src/
├── banco-de-dados/
├── implantacao/
├── documentacao/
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

## Releases e imagens Docker

O projeto possui automação para construir e publicar as imagens do backend e frontend no GitHub Container Registry (GHCR), além de gerar GitHub Releases quando uma tag `v*` é enviada.

- [Histórico de versões](HISTORICO-DE-ALTERACOES.md)
- [Guia de Releases e Packages](documentacao/RELEASES-E-PACKAGES.md)
- [Releases do projeto](https://github.com/WendellSantoss/cs-erp/releases)
- [Packages do projeto](https://github.com/users/WendellSantoss/packages?repo_name=cs-erp)

As imagens são publicadas em `ghcr.io/wendellsantoss/cs-erp-backend` e `ghcr.io/wendellsantoss/cs-erp-frontend`. Consulte o guia antes de criar uma tag. O fluxo de publicação é executado após o merge na branch principal e em tags de versão.

## Instalação e documentação
- [Instalação e execução](documentacao/INSTALACAO-E-EXECUCAO.md)
- [Arquitetura](documentacao/ARQUITETURA.md)
- [Plataforma, cadastros e endpoints](documentacao/PLATAFORMA.md)
- [Módulos e escopo funcional](documentacao/MODULOS.md)
- [Modelo de dados](documentacao/BANCO-DE-DADOS.md)
- [Segurança](documentacao/SEGURANCA.md)
- [Plano de evolução](documentacao/PLANO-DE-EVOLUCAO.md)
- [Contribuição](COMO-CONTRIBUIR.md)

## Limitações conhecidas
Esta entrega não é um ERP completo nem está pronta para produção. A autenticação ainda não tem refresh token rotativo, revogação server-side, MFA ou recuperação de senha. O controle de estoque precisa de testes PostgreSQL, concorrência e otimização para alto volume. As telas completas de cadastros e estoque e os módulos de compras, vendas, financeiro, agricultura, indústria e operações ainda precisam ser desenvolvidos.
