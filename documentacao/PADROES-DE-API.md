# padrões de api

este documento reúne convenções para novos endpoints do cs-erp. antes de alterar uma rota existente, confira seus consumidores e testes.

## endereçamento

- manter as rotas sob `/api/v1`.
- usar substantivos no plural para coleções.
- usar identificadores no caminho para operações sobre um recurso.
- evitar criar uma segunda rota para uma operação já atendida.

## métodos e respostas

| operação | método | resposta esperada |
|---|---|---|
| consultar coleção | get | 200 |
| consultar recurso | get | 200 ou 404 |
| criar recurso | post | 201 |
| substituir recurso | put | 200 |
| atualizar parcialmente | patch | 200 |
| excluir recurso | delete | 204 quando não houver corpo |

## validação e erros

utilize schemas pydantic para validar entradas. retorne códigos http coerentes: 400 para solicitação inválida, 401 para ausência de autenticação, 403 para falta de permissão, 404 para recurso inexistente e 409 para conflito de estado ou unicidade.

as respostas de erro não devem revelar sql, caminhos internos, credenciais ou detalhes de infraestrutura.

## isolamento por empresa

toda consulta e alteração de dados empresariais deve aplicar o escopo da empresa do usuário autenticado. nunca confie em `company_id` enviado livremente pelo cliente para autorizar acesso.

## paginação

coleções extensas devem oferecer limite e deslocamento ou mecanismo de paginação equivalente. defina limites máximos no servidor e ordenação determinística.
