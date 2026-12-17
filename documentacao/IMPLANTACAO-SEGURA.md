# checklist de implantação segura

este checklist deve ser preenchido para cada ambiente. a presença dos itens neste documento não significa que foram executados ou aprovados.

## preparação da mudança
- [ ] definir responsável técnico e aprovador.
- [ ] confirmar versão, tag e commit do artefato.
- [ ] revisar alterações e dependências.
- [ ] executar testes automatizados relevantes.
- [ ] validar migrações em cópia isolada do banco.
- [ ] gerar backup e confirmar possibilidade de restauração.
- [ ] definir plano de rollback e critérios de interrupção.

## segredos e identidade
- [ ] gerar secret_key forte e exclusiva para o ambiente.
- [ ] guardar segredos fora do git e restringir seu acesso.
- [ ] remover credenciais de exemplo.
- [ ] revisar usuários, papéis e contas de serviço.
- [ ] definir processo de rotação em caso de exposição.
- [ ] verificar que contas administrativas usam autenticação apropriada.

## rede e aplicação
- [ ] expor somente portas necessárias.
- [ ] habilitar https no ponto de entrada.
- [ ] restringir cors às origens autorizadas.
- [ ] não expor diretamente o banco à internet.
- [ ] configurar limites de requisição no proxy ou gateway.
- [ ] definir cabeçalhos de segurança no proxy.
- [ ] desabilitar ferramentas de depuração em produção.
- [ ] verificar logs para evitar dados sensíveis.

## banco de dados
- [ ] criar usuário de aplicação com privilégios mínimos.
- [ ] separar credenciais por ambiente.
- [ ] validar conectividade e regras de firewall.
- [ ] aplicar migrações de forma controlada.
- [ ] configurar backup automatizado e retenção.
- [ ] executar restauração de teste.
- [ ] monitorar espaço, conexões e desempenho.

## observabilidade e continuidade
- [ ] monitorar /api/v1/health.
- [ ] monitorar /api/v1/ready.
- [ ] definir alertas para erros e indisponibilidade.
- [ ] definir retenção e proteção dos logs.
- [ ] documentar contatos e escalonamento.
- [ ] definir rpo e rto com os responsáveis pelo negócio.
- [ ] testar procedimento de recuperação.

## aprovação

| campo | registro |
|---|---|
| ambiente | |
| versão/commit | |
| responsável técnico | |
| data e hora | |
| backup validado | |
| testes executados | |
| pendências aceitas | |
| aprovador | |

**importante:** o estado atual do cs-erp ainda é de desenvolvimento. este checklist não significa que o sistema esteja pronto para produção; funcionalidades pendentes e riscos devem ser resolvidos antes de uma implantação real.
