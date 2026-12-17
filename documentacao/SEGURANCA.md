# segurança

## controles implementados
- senhas armazenadas com argon2id.
- tokens jwt assinados e com expiração configurável.
- verificação de usuário e empresa ativos em cada requisição autenticada.
- autorização inicial por papéis no servidor.
- escopo de usuários e filiais limitado à empresa autenticada.
- associação de filial validada dentro da empresa do usuário.
- auditoria de login e operações de criação.
- segredo configurável por variável de ambiente; produção rejeita a chave de desenvolvimento.

## requisitos ainda pendentes
- token de renovação com rotação e revogação efetiva de sessões.
- mfa, recuperação de senha e bloqueio após tentativas falhas.
- rate limiting, monitoramento e permissões granulares por recurso.
- política de retenção, consulta e exportação da auditoria.
- testes de integração postgresql e revisão independente de segurança.
- gestão de segredos e configuração cors por ambiente.

## multiempresa
o escopo empresarial é derivado da identidade autenticada. as rotas de usuários e filiais filtram os dados pelo identificador da empresa do usuário autenticado. o identificador enviado pelo cliente não substitui esse contexto. os testes cobrem tentativa de consultar usuários de outra empresa e tentativa de forçar a criação de filial em organização diferente.

## operação
nunca utilize os valores locais de .env.example em produção. gere uma chave aleatória forte, proteja as credenciais do banco e publique a api somente após completar os controles pendentes e validar a implantação.
