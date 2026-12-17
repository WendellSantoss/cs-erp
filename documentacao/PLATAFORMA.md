# plataforma empresarial e cadastros

## escopo implementado
a plataforma centraliza identidade e limites organizacionais:
- empresas e filiais.
- usuários vinculados a uma empresa e, opcionalmente, a uma filial.
- papéis iniciais por empresa.
- autenticação jwt com senha armazenada em argon2id.
- auditoria inicial de logins e cadastros.
- isolamento por empresa no servidor.
- cadastros de clientes, fornecedores, produtos e depósitos.
- livro de movimentos de estoque com entradas, saídas e ajustes positivos.

## inicialização
1. configure .env com database_url e secret_key.
2. execute as migrações: alembic -c servidor/alembic.ini upgrade head.
3. crie a primeira empresa e administrador pelo comando documentado em setup.md.
4. inicie a api com uvicorn app.main:app --app-dir servidor --reload.

não existe cadastro público de empresas ou usuários administradores.

## endpoints
| método | rota | acesso |
|---|---|---|
| post | /api/v1/auth/login | público |
| get | /api/v1/auth/me | autenticado |
| post | /api/v1/auth/logout | autenticado (remove token no cliente) |
| get | /api/v1/companies/current | autenticado |
| get / post | /api/v1/branches | autenticado / administrador |
| get / post | /api/v1/users | administrador |
| get / post | /api/v1/customers | autenticado / administrador ou comercial |
| get / post | /api/v1/suppliers | autenticado / administrador ou compras |
| get / post | /api/v1/products | autenticado / administrador ou estoque |
| get / post | /api/v1/warehouses | autenticado / administrador ou estoque |
| get | /api/v1/inventory/stock | autenticado |
| get | /api/v1/inventory/movements | autenticado |
| post | /api/v1/inventory/movements | administrador ou estoque |

## regras de estoque
- cada movimento pertence a uma empresa, produto e depósito.
- produto e depósito são verificados no escopo da empresa autenticada.
- a quantidade deve ser positiva e o tipo é entrada, saída ou ajuste.
- saídas não podem ultrapassar o saldo disponível.
- os movimentos são mantidos como histórico; não há exclusão física pela api.
- o saldo é calculado a partir do livro de movimentos.

## controles e limitações
- o escopo empresarial é derivado da identidade autenticada.
- senhas são armazenadas com argon2id; tokens jwt possuem expiração.
- encerramento de sessão ainda não revoga token no servidor.
- token de renovação com rotação, mfa, recuperação de senha, limitação de requisições, permissões granulares e consulta administrativa de auditoria ainda estão pendentes.
- o saldo atual é calculado por consulta aos movimentos; otimização por agregação/índices e testes de concorrência precisam ser feitos antes de grandes volumes.
- a ci usa sqlite. a integração real com postgresql ainda precisa de teste específico.
- não utilizar em produção antes de concluir hardening e revisão de segurança.
