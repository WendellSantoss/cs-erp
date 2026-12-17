# Como contribuir com o CS-ERP

Obrigado pelo interesse em contribuir com o CS-ERP. Este guia descreve o fluxo esperado para propor alterações.

## Idioma e comunicação

Utilize português nos títulos e descrições de issues, pull requests, documentação e mensagens de commit sempre que possível. Mantenha identificadores de código e nomes exigidos por ferramentas conforme as convenções técnicas.

## Antes de começar

1. Consulte as issues abertas para verificar se o assunto já está sendo tratado.
2. Para mudanças relevantes, descreva a proposta em uma issue antes de iniciar.
3. Não inclua credenciais, tokens, dados pessoais ou informações reais de clientes.

## Fluxo de trabalho

1. Atualize sua branch a partir de `main`.
2. Crie uma branch com um prefixo adequado: `feature/`, `fix/`, `docs/`, `test/` ou `refactor/`.
3. Faça alterações pequenas, coesas e relacionadas ao objetivo.
4. Adicione ou atualize testes quando houver mudança de comportamento.
5. Execute as verificações disponíveis no projeto.
6. Abra uma pull request em português, explicando contexto, solução, testes executados e limitações conhecidas.
7. Aguarde revisão antes de integrar a alteração.

## Organização do projeto

- `backend/`: serviços e lógica de servidor.
- `frontend/`: interface da aplicação.
- `banco-de-dados/`: materiais relacionados ao banco de dados.
- `documentacao/`: documentação técnica e funcional.
- `implantacao/`: orientações e artefatos de implantação.
- `.github/`: automações e modelos de colaboração.

Respeite a estrutura existente e evite criar arquivos duplicados ou diretórios sem finalidade definida.

## Padrão de commits

Prefira mensagens objetivas, em português, seguindo um padrão consistente:

- `feat(estoque): adicionar consulta de movimentações`
- `fix(financeiro): corrigir validação de vencimento`
- `test(clientes): cobrir cadastro de cliente`
- `docs(arquitetura): atualizar documentação dos módulos`
- `refactor(usuarios): simplificar serviço de autenticação`

## Critérios para pull requests

Uma pull request deve:

- Ter objetivo e escopo claramente descritos.
- Informar como validar a alteração.
- Incluir testes pertinentes ou justificar sua ausência.
- Atualizar a documentação afetada.
- Considerar autenticação, autorização e isolamento entre empresas.
- Evitar alterações não relacionadas.
- Não introduzir segredos, dados reais ou dependências desnecessárias.

## Revisão

A revisão pode solicitar ajustes, testes adicionais ou esclarecimentos. Uma aprovação não substitui a execução das verificações automatizadas e não significa que funcionalidades não testadas estejam validadas.

## Código de conduta

Ao participar, siga o [Código de Conduta](CODE_OF_CONDUCT.md) e a [Política de Segurança](SECURITY.md).
