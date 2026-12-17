# Segurança

## Controles implementados
- Senhas armazenadas com Argon2id.
- Tokens JWT assinados e com expiração configurável.
- Verificação de usuário e empresa ativos em cada requisição autenticada.
- Autorização inicial por papéis no servidor.
- Escopo de usuários e filiais limitado à empresa autenticada.
- Associação de filial validada dentro da empresa do usuário.
- Auditoria de login e operações de criação.
- Segredo configurável por variável de ambiente; produção rejeita a chave de desenvolvimento.

## Requisitos ainda pendentes
- Token de renovação com rotação e revogação efetiva de sessões.
- MFA, recuperação de senha e bloqueio após tentativas falhas.
- Rate limiting, monitoramento e permissões granulares por recurso.
- Política de retenção, consulta e exportação da auditoria.
- Testes de integração PostgreSQL e revisão independente de segurança.
- Gestão de segredos e configuração CORS por ambiente.

## Multiempresa
O escopo empresarial é derivado da identidade autenticada. As rotas de usuários e filiais filtram os dados pelo identificador da empresa do usuário autenticado. O identificador enviado pelo cliente não substitui esse contexto. Os testes cobrem tentativa de consultar usuários de outra empresa e tentativa de forçar a criação de filial em organização diferente.

## Operação
Nunca utilize os valores locais de .env.example em produção. Gere uma chave aleatória forte, proteja as credenciais do banco e publique a API somente após completar os controles pendentes e validar a implantação.
