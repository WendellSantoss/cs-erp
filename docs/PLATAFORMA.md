# Plataforma empresarial

## Escopo desta entrega
A camada de plataforma concentra a identidade e os limites organizacionais do CS-ERP:
- Empresas e filiais.
- Usuários vinculados a uma empresa e, opcionalmente, a uma filial.
- Papéis iniciais por empresa (administrador e operador).
- Autenticação por token de acesso.
- Registro de eventos de auditoria.
- Escopo multiempresa aplicado no backend.

## Inicialização
1. Configure `.env` com `DATABASE_URL` e `SECRET_KEY`.
2. Execute as migrações: `alembic -c backend/alembic.ini upgrade head`.
3. Crie a empresa e o primeiro administrador com `python -m scripts.criar_administrador --nome "Empresa" --slug empresa --administrador "Administrador" --email admin@empresa.com`.
4. Informe a senha no prompt interativo.
5. Inicie a API com `uvicorn app.main:app --app-dir backend --reload`.

Não existe cadastro público de empresas ou usuários administradores. A criação inicial é uma operação explícita do operador do ambiente.

## Endpoints
| Método | Rota | Acesso |
|---|---|---|
| POST | `/api/v1/auth/login` | Público |
| GET | `/api/v1/auth/me` | Autenticado |
| POST | `/api/v1/auth/logout` | Autenticado (descarte do token no cliente) |
| GET | `/api/v1/companies/current` | Autenticado |
| GET | `/api/v1/branches` | Autenticado |
| POST | `/api/v1/branches` | Administrador |
| GET | `/api/v1/users` | Administrador |
| POST | `/api/v1/users` | Administrador |

## Controles
- Senhas armazenadas com Argon2id.
- Tokens JWT com algoritmo configurado no servidor e expiração.
- Empresa do usuário obtida da identidade autenticada; não se aceita empresa arbitrária no corpo das rotas.
- Consultas de usuários e filiais limitadas à empresa do usuário.
- Filial informada ao criar usuário é validada dentro da mesma empresa.
- Auditoria registra criação de usuário/filial e login sem armazenar senha ou token.

## Limitações e próximos passos
A entrega inicial usa tokens de acesso stateless. Logout no cliente não revoga um token já emitido; revogação, refresh token rotativo, MFA, recuperação de senha, rate limiting, trilha de alterações detalhada e permissões granulares por recurso ainda precisam ser implementados. Antes de produção, adicionar testes de integração PostgreSQL, política de retenção de auditoria, gestão de segredos, monitoramento e revisão de segurança.
