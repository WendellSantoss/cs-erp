# guia de contribuição

## idioma
utilize português nos títulos e descrições de pull requests, issues, documentação e mensagens de commit, sempre que possível. identificadores de código seguem convenções técnicas consistentes.

## fluxo
1. atualize sua branch a partir de `main`.
2. crie uma branch com prefixo: `feature/`, `fix/`, `docs/`, `test/` ou `refactor/`.
3. implemente uma alteração pequena e coesa.
4. adicione ou atualize testes.
5. execute testes e verificações locais.
6. abra uma pull request em português, descrevendo contexto, solução, testes e limitações.
7. não faça merge sem revisão e aprovação.

## organização
- backend: módulos por domínio em `backend/app/modules/`.
- frontend: funcionalidades em `frontend/src/features/`.
- documentação técnica em `docs/`.
- migrações exclusivamente pelo alembic.

## commits
- `feat(financeiro): adicionar contas a pagar`
- `fix(estoque): impedir saldo negativo`
- `test(vendas): cobrir cancelamento de pedido`
- `docs(arquitetura): atualizar visão dos módulos`

## critérios de aceite
- funcionalidade documentada.
- testes relevantes aprovados.
- validação de permissões e isolamento por empresa.
- sem segredos, credenciais ou dados pessoais reais.
- sem regressões.
