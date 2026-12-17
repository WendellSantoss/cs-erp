# Plataforma empresarial e cadastros

## Escopo implementado
A plataforma centraliza identidade e limites organizacionais:
- Empresas e filiais.
- Usuários vinculados a uma empresa e, opcionalmente, a uma filial.
- Papéis iniciais por empresa.
- Autenticação JWT com senha armazenada em Argon2id.
- Auditoria inicial de logins e cadastros.
- Isolamento por empresa no servidor.
- Cadastros de clientes, fornecedores, produtos e depósitos.
- Livro de movimentos de estoque com entradas, saídas e ajustes positivos.

## Inicialização
1. Configure .env com DATABASE_URL e SECRET_KEY.
2. Execute as migrações: alembic -c servidor/alembic.ini upgrade head.
3. Crie a primeira empresa e administrador pelo comando documentado em SETUP.md.
4. Inicie a API com uvicorn app.main:app --app-dir servidor --reload.

Não existe cadastro público de empresas ou usuários administradores.

## Endpoints
| Método | Rota | Acesso |
|---|---|---|
| POST | /api/v1/auth/login | Público |
| GET | /api/v1/auth/me | Autenticado |
| POST | /api/v1/auth/logout | Autenticado (remove token no cliente) |
| GET | /api/v1/companies/current | Autenticado |
| GET / POST | /api/v1/branches | Autenticado / administrador |
| GET / POST | /api/v1/users | Administrador |
| GET / POST | /api/v1/customers | Autenticado / administrador ou comercial |
| GET / POST | /api/v1/suppliers | Autenticado / administrador ou compras |
| GET / POST | /api/v1/products | Autenticado / administrador ou estoque |
| GET / POST | /api/v1/warehouses | Autenticado / administrador ou estoque |
| GET | /api/v1/inventory/stock | Autenticado |
| GET | /api/v1/inventory/movements | Autenticado |
| POST | /api/v1/inventory/movements | Administrador ou estoque |

## Regras de estoque
- Cada movimento pertence a uma empresa, produto e depósito.
- Produto e depósito são verificados no escopo da empresa autenticada.
- A quantidade deve ser positiva e o tipo é entrada, saída ou ajuste.
- Saídas não podem ultrapassar o saldo disponível.
- Os movimentos são mantidos como histórico; não há exclusão física pela API.
- O saldo é calculado a partir do livro de movimentos.

## Controles e limitações
- O escopo empresarial é derivado da identidade autenticada.
- Senhas são armazenadas com Argon2id; tokens JWT possuem expiração.
- Encerramento de sessão ainda não revoga token no servidor.
- Token de renovação com rotação, MFA, recuperação de senha, limitação de requisições, permissões granulares e consulta administrativa de auditoria ainda estão pendentes.
- O saldo atual é calculado por consulta aos movimentos; otimização por agregação/índices e testes de concorrência precisam ser feitos antes de grandes volumes.
- A CI usa SQLite. A integração real com PostgreSQL ainda precisa de teste específico.
- Não utilizar em produção antes de concluir hardening e revisão de segurança.
