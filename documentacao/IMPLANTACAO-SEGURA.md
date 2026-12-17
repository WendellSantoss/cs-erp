# Checklist de implantação segura

Este checklist deve ser preenchido para cada ambiente. A presença dos itens neste documento não significa que foram executados ou aprovados.

## Preparação da mudança
- [ ] Definir responsável técnico e aprovador.
- [ ] Confirmar versão, tag e commit do artefato.
- [ ] Revisar alterações e dependências.
- [ ] Executar testes automatizados relevantes.
- [ ] Validar migrações em cópia isolada do banco.
- [ ] Gerar backup e confirmar possibilidade de restauração.
- [ ] Definir plano de rollback e critérios de interrupção.

## Segredos e identidade
- [ ] Gerar SECRET_KEY forte e exclusiva para o ambiente.
- [ ] Guardar segredos fora do Git e restringir seu acesso.
- [ ] Remover credenciais de exemplo.
- [ ] Revisar usuários, papéis e contas de serviço.
- [ ] Definir processo de rotação em caso de exposição.
- [ ] Verificar que contas administrativas usam autenticação apropriada.

## Rede e aplicação
- [ ] Expor somente portas necessárias.
- [ ] Habilitar HTTPS no ponto de entrada.
- [ ] Restringir CORS às origens autorizadas.
- [ ] Não expor diretamente o banco à internet.
- [ ] Configurar limites de requisição no proxy ou gateway.
- [ ] Definir cabeçalhos de segurança no proxy.
- [ ] Desabilitar ferramentas de depuração em produção.
- [ ] Verificar logs para evitar dados sensíveis.

## Banco de dados
- [ ] Criar usuário de aplicação com privilégios mínimos.
- [ ] Separar credenciais por ambiente.
- [ ] Validar conectividade e regras de firewall.
- [ ] Aplicar migrações de forma controlada.
- [ ] Configurar backup automatizado e retenção.
- [ ] Executar restauração de teste.
- [ ] Monitorar espaço, conexões e desempenho.

## Observabilidade e continuidade
- [ ] Monitorar /api/v1/health.
- [ ] Monitorar /api/v1/ready.
- [ ] Definir alertas para erros e indisponibilidade.
- [ ] Definir retenção e proteção dos logs.
- [ ] Documentar contatos e escalonamento.
- [ ] Definir RPO e RTO com os responsáveis pelo negócio.
- [ ] Testar procedimento de recuperação.

## Aprovação

| Campo | Registro |
|---|---|
| Ambiente | |
| Versão/commit | |
| Responsável técnico | |
| Data e hora | |
| Backup validado | |
| Testes executados | |
| Pendências aceitas | |
| Aprovador | |

**Importante:** o estado atual do CS-ERP ainda é de desenvolvimento. Este checklist não significa que o sistema esteja pronto para produção; funcionalidades pendentes e riscos devem ser resolvidos antes de uma implantação real.
