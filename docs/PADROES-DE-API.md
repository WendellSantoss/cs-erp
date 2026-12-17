# Padrões de API

Este documento reúne convenções para novos endpoints do CS-ERP. Antes de alterar uma rota existente, confira seus consumidores e testes.

## Endereçamento

- Manter as rotas sob `/api/v1`.
- Usar substantivos no plural para coleções.
- Usar identificadores no caminho para operações sobre um recurso.
- Evitar criar uma segunda rota para uma operação já atendida.

## Métodos e respostas

| Operação | Método | Resposta esperada |
|---|---|---|
| Consultar coleção | GET | 200 |
| Consultar recurso | GET | 200 ou 404 |
| Criar recurso | POST | 201 |
| Substituir recurso | PUT | 200 |
| Atualizar parcialmente | PATCH | 200 |
| Excluir recurso | DELETE | 204 quando não houver corpo |

## Validação e erros

Utilize schemas Pydantic para validar entradas. Retorne códigos HTTP coerentes: 400 para solicitação inválida, 401 para ausência de autenticação, 403 para falta de permissão, 404 para recurso inexistente e 409 para conflito de estado ou unicidade.

As respostas de erro não devem revelar SQL, caminhos internos, credenciais ou detalhes de infraestrutura.

## Isolamento por empresa

Toda consulta e alteração de dados empresariais deve aplicar o escopo da empresa do usuário autenticado. Nunca confie em `company_id` enviado livremente pelo cliente para autorizar acesso.

## Paginação

Coleções extensas devem oferecer limite e deslocamento ou mecanismo de paginação equivalente. Defina limites máximos no servidor e ordenação determinística.
