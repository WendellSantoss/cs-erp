# Guia de contribuição

## Idioma
Utilize português nos títulos e descrições de Pull Requests, issues, documentação e mensagens de commit, sempre que possível. Identificadores de código seguem convenções técnicas consistentes.

## Fluxo
1. Atualize sua branch a partir de `main`.
2. Crie uma branch com prefixo: `feature/`, `fix/`, `docs/`, `test/` ou `refactor/`.
3. Implemente uma alteração pequena e coesa.
4. Adicione ou atualize testes.
5. Execute testes e verificações locais.
6. Abra uma Pull Request em português, descrevendo contexto, solução, testes e limitações.
7. Não faça merge sem revisão e aprovação.

## Organização
- Backend: módulos por domínio em `backend/app/modules/`.
- Frontend: funcionalidades em `frontend/src/features/`.
- Documentação técnica em `docs/`.
- Migrações exclusivamente pelo Alembic.

## Commits
- `feat(financeiro): adicionar contas a pagar`
- `fix(estoque): impedir saldo negativo`
- `test(vendas): cobrir cancelamento de pedido`
- `docs(arquitetura): atualizar visão dos módulos`

## Critérios de aceite
- Funcionalidade documentada.
- Testes relevantes aprovados.
- Validação de permissões e isolamento por empresa.
- Sem segredos, credenciais ou dados pessoais reais.
- Sem regressões.
