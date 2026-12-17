# Segurança

## Requisitos
- Autenticação com senhas armazenadas por hash forte.
- Autorização no backend por papel, permissão, empresa e unidade.
- Princípio do menor privilégio.
- Proteção CSRF quando houver autenticação por cookies.
- CORS restritivo por ambiente.
- Validação de entrada e consultas parametrizadas.
- Limitação de tentativas de autenticação e rate limiting.
- Segredos por variáveis de ambiente ou gerenciador de segredos.
- Logs sem senhas, tokens ou dados financeiros sensíveis.
- Auditoria de operações críticas.

## Multiempresa
O escopo empresarial deve ser derivado da identidade autenticada. Não confiar em `company_id` enviado livremente pelo cliente. Testes devem verificar tentativas de acesso cruzado entre empresas.

## Estado atual
Esta etapa fornece apenas estrutura técnica. Autenticação, autorização, auditoria operacional, proteção de dados e hardening ainda precisam ser implementados e testados antes de qualquer uso real.
