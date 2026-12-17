# Checklist de revisão de segurança

Use esta lista em alterações que envolvam autenticação, autorização, dados empresariais ou infraestrutura.

## Identidade e sessão

- [ ] Senhas armazenadas somente com algoritmo de hash apropriado.
- [ ] Segredos obtidos de variáveis de ambiente ou gerenciador de segredos.
- [ ] Chaves de produção fortes e diferentes entre ambientes.
- [ ] Tokens validados quanto a assinatura, expiração e algoritmo permitido.
- [ ] Respostas de autenticação não revelam se uma conta específica existe.

## Autorização e isolamento

- [ ] Cada rota protegida exige autenticação.
- [ ] Papéis são verificados no servidor.
- [ ] Consultas empresariais filtram pela empresa do usuário.
- [ ] Identificadores fornecidos pelo cliente não permitem acesso a dados de outra empresa.
- [ ] Operações críticas geram registro de auditoria.

## Dados e transporte

- [ ] Entradas são validadas por schemas.
- [ ] Consultas usam ORM ou parâmetros, sem concatenação insegura de SQL.
- [ ] CORS contém somente origens necessárias.
- [ ] Logs não incluem senhas, tokens ou dados pessoais desnecessários.
- [ ] Comunicação externa utiliza TLS em produção.

## Entrega

- [ ] Testes de autorização e isolamento cobrem sucesso e negação.
- [ ] Dependências são revisadas e atualizadas.
- [ ] Migrações foram revisadas.
- [ ] Configurações de produção não usam valores de desenvolvimento.

Marcar um item exige evidência verificável, como teste automatizado, configuração revisada ou procedimento documentado.
