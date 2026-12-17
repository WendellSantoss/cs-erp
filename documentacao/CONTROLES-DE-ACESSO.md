# controles de acesso e isolamento empresarial

## objetivo

definir critérios para implementar e revisar autorização no cs-erp. este documento é uma referência de projeto; não afirma que todas as permissões descritas já estejam implementadas.

## princípios
- negar por padrão quando não houver permissão explícita.
- autenticação identifica o usuário; autorização decide o que ele pode fazer.
- o backend é a autoridade final de acesso.
- o escopo empresarial vem da identidade autenticada e do contexto validado no servidor.
- ocultar uma ação no frontend nunca substitui a verificação na api.
- ações privilegiadas e alterações sensíveis devem ser auditáveis.

## dimensões de autorização

| dimensão | pergunta de controle |
|---|---|
| identidade | quem está realizando a operação? |
| empresa | a qual empresa o usuário pertence? |
| filial | a operação está limitada às filiais autorizadas? |
| papel | qual conjunto de responsabilidades foi atribuído? |
| recurso | o usuário pode acessar este tipo de dado? |
| ação | pode consultar, criar, alterar, aprovar ou excluir? |
| contexto | o estado atual permite a operação? |

## matriz funcional de referência

os papéis são ilustrativos e precisam ser confirmados com as regras do negócio.

| ação | administrador | gestor do módulo | operador | consulta |
|---|---|---|---|---|
| consultar dados autorizados | sim | sim | conforme módulo | sim |
| criar registros | sim | sim | conforme função | não |
| alterar registros | sim | conforme módulo | conforme função | não |
| aprovar operação | conforme política | conforme alçada | não por padrão | não |
| gerenciar usuários | conforme política | não por padrão | não | não |
| alterar configurações | sim | não por padrão | não | não |
| consultar auditoria | conforme política | conforme escopo | não por padrão | não |

## verificações por endpoint
1. exigir autenticação quando o recurso não for público.
2. obter empresa e usuário do contexto autenticado.
3. validar papel e permissão para a ação.
4. consultar o recurso já limitado ao escopo autorizado.
5. validar filial, estado e regras do domínio.
6. executar alterações em transação quando necessário.
7. registrar auditoria para operações relevantes.
8. retornar erro sem revelar dados de outro escopo.

## testes de isolamento

cada módulo com dados empresariais deve cobrir:
- usuário da empresa a consulta recurso da empresa a.
- usuário da empresa a tenta consultar recurso da empresa b.
- usuário da empresa a tenta alterar recurso da empresa b.
- usuário sem papel necessário tenta executar ação restrita.
- identificador de empresa enviado no corpo não substitui o contexto autenticado.
- associação de filial de outra empresa é rejeitada.

os testes devem utilizar empresas e usuários fictícios e verificar o código http e a ausência de vazamento no corpo da resposta.

## revisão periódica

revise permissões quando houver novo papel, módulo, endpoint, integração ou mudança de estrutura empresarial. remova permissões não utilizadas e documente exceções com justificativa e responsável.
