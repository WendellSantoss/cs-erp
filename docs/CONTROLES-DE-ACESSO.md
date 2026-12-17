# Controles de acesso e isolamento empresarial

## Objetivo

Definir critérios para implementar e revisar autorização no CS-ERP. Este documento é uma referência de projeto; não afirma que todas as permissões descritas já estejam implementadas.

## Princípios
- Negar por padrão quando não houver permissão explícita.
- Autenticação identifica o usuário; autorização decide o que ele pode fazer.
- O backend é a autoridade final de acesso.
- O escopo empresarial vem da identidade autenticada e do contexto validado no servidor.
- Ocultar uma ação no frontend nunca substitui a verificação na API.
- Ações privilegiadas e alterações sensíveis devem ser auditáveis.

## Dimensões de autorização

| Dimensão | Pergunta de controle |
|---|---|
| Identidade | Quem está realizando a operação? |
| Empresa | A qual empresa o usuário pertence? |
| Filial | A operação está limitada às filiais autorizadas? |
| Papel | Qual conjunto de responsabilidades foi atribuído? |
| Recurso | O usuário pode acessar este tipo de dado? |
| Ação | Pode consultar, criar, alterar, aprovar ou excluir? |
| Contexto | O estado atual permite a operação? |

## Matriz funcional de referência

Os papéis são ilustrativos e precisam ser confirmados com as regras do negócio.

| Ação | Administrador | Gestor do módulo | Operador | Consulta |
|---|---|---|---|---|
| Consultar dados autorizados | Sim | Sim | Conforme módulo | Sim |
| Criar registros | Sim | Sim | Conforme função | Não |
| Alterar registros | Sim | Conforme módulo | Conforme função | Não |
| Aprovar operação | Conforme política | Conforme alçada | Não por padrão | Não |
| Gerenciar usuários | Conforme política | Não por padrão | Não | Não |
| Alterar configurações | Sim | Não por padrão | Não | Não |
| Consultar auditoria | Conforme política | Conforme escopo | Não por padrão | Não |

## Verificações por endpoint
1. Exigir autenticação quando o recurso não for público.
2. Obter empresa e usuário do contexto autenticado.
3. Validar papel e permissão para a ação.
4. Consultar o recurso já limitado ao escopo autorizado.
5. Validar filial, estado e regras do domínio.
6. Executar alterações em transação quando necessário.
7. Registrar auditoria para operações relevantes.
8. Retornar erro sem revelar dados de outro escopo.

## Testes de isolamento

Cada módulo com dados empresariais deve cobrir:
- Usuário da empresa A consulta recurso da empresa A.
- Usuário da empresa A tenta consultar recurso da empresa B.
- Usuário da empresa A tenta alterar recurso da empresa B.
- Usuário sem papel necessário tenta executar ação restrita.
- Identificador de empresa enviado no corpo não substitui o contexto autenticado.
- Associação de filial de outra empresa é rejeitada.

Os testes devem utilizar empresas e usuários fictícios e verificar o código HTTP e a ausência de vazamento no corpo da resposta.

## Revisão periódica

Revise permissões quando houver novo papel, módulo, endpoint, integração ou mudança de estrutura empresarial. Remova permissões não utilizadas e documente exceções com justificativa e responsável.
