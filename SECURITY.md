# Política de segurança

## Reportar uma vulnerabilidade

Não publique detalhes de vulnerabilidades, credenciais, tokens, dados pessoais ou caminhos de exploração em issues públicas.

Utilize a opção **Private vulnerability reporting** na área **Security** deste repositório, quando disponível, para encaminhar o relato de forma privada aos mantenedores.

Inclua, sempre que possível:

- componente e versão afetados;
- impacto observado;
- condições necessárias para reproduzir o problema;
- evidências sem dados pessoais ou segredos;
- sugestão de correção, se houver.

## Cuidados ao executar o projeto

- Gere uma chave secreta exclusiva para cada ambiente.
- Não reutilize a senha de exemplo do Docker Compose em ambientes compartilhados.
- Não envie arquivos `.env`, tokens ou credenciais para o Git.
- Restrinja o acesso ao PostgreSQL e aos serviços administrativos.
- Faça backups e teste periodicamente a restauração.

## Escopo

Esta política se aplica ao código e às configurações mantidas neste repositório. A existência deste documento não significa que o sistema tenha sido certificado ou submetido a uma auditoria independente.
