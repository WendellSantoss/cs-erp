# checklist de revisão de segurança

use esta lista em alterações que envolvam autenticação, autorização, dados empresariais ou infraestrutura.

## identidade e sessão

- [ ] senhas armazenadas somente com algoritmo de hash apropriado.
- [ ] segredos obtidos de variáveis de ambiente ou gerenciador de segredos.
- [ ] chaves de produção fortes e diferentes entre ambientes.
- [ ] tokens validados quanto a assinatura, expiração e algoritmo permitido.
- [ ] respostas de autenticação não revelam se uma conta específica existe.

## autorização e isolamento

- [ ] cada rota protegida exige autenticação.
- [ ] papéis são verificados no servidor.
- [ ] consultas empresariais filtram pela empresa do usuário.
- [ ] identificadores fornecidos pelo cliente não permitem acesso a dados de outra empresa.
- [ ] operações críticas geram registro de auditoria.

## dados e transporte

- [ ] entradas são validadas por schemas.
- [ ] consultas usam orm ou parâmetros, sem concatenação insegura de sql.
- [ ] cors contém somente origens necessárias.
- [ ] logs não incluem senhas, tokens ou dados pessoais desnecessários.
- [ ] comunicação externa utiliza tls em produção.

## entrega

- [ ] testes de autorização e isolamento cobrem sucesso e negação.
- [ ] dependências são revisadas e atualizadas.
- [ ] migrações foram revisadas.
- [ ] configurações de produção não usam valores de desenvolvimento.

marcar um item exige evidência verificável, como teste automatizado, configuração revisada ou procedimento documentado.
