# Plano de resposta a incidentes de segurança

## Objetivo

Orientar a resposta inicial a incidentes que afetem confidencialidade, integridade ou disponibilidade do CS-ERP. O procedimento deve ser adaptado à infraestrutura e às responsabilidades de cada implantação e não substitui obrigações legais ou avaliação especializada.

## 1. Preparação
- Definir responsáveis técnicos e substitutos.
- Manter inventário de aplicações, bancos, integrações e ambientes.
- Proteger acessos administrativos com menor privilégio.
- Manter backups isolados e testar restauração.
- Definir canal privado de comunicação e contatos de escalonamento.

## 2. Identificação e registro
- Registrar horário de detecção e ambiente afetado.
- Preservar logs e evidências originais com acesso restrito.
- Registrar sintomas, serviços envolvidos e impacto observado.
- Não inserir segredos ou dados pessoais em tickets comuns.
- Não apagar evidências nem reiniciar serviços sem avaliar o impacto na investigação.

## 3. Classificação
Avaliar alcance, duração, possibilidade de exploração, dados afetados e impacto operacional. Classificar a gravidade e indicar um responsável pelo acompanhamento.

## 4. Contenção
- Restringir credenciais ou integrações comprometidas.
- Isolar componentes afetados quando necessário.
- Bloquear acessos indevidos sem destruir evidências.
- Avaliar a suspensão temporária de funcionalidades.
- Não executar ações destrutivas sem confirmar escopo e autorização.

## 5. Erradicação e recuperação
- Corrigir a causa raiz e revisar configurações relacionadas.
- Rotacionar segredos potencialmente expostos.
- Restaurar dados somente de cópia de segurança validada.
- Aplicar migrações e atualizações de forma controlada.
- Executar testes de regressão, autorização e integridade.
- Monitorar o ambiente após a retomada.

## 6. Comunicação
Comunicar fatos confirmados, impacto conhecido, medidas tomadas e próximos passos. Evitar especulação. Avaliar com responsáveis legais e de privacidade eventuais obrigações de comunicação a titulares ou autoridades.

## 7. Pós-incidente
- Elaborar linha do tempo.
- Documentar causa raiz e fatores contribuintes.
- Registrar ações corretivas com responsáveis.
- Criar testes que impeçam recorrência.
- Atualizar procedimentos operacionais.

## Registro mínimo

| Campo | Informação |
|---|---|
| Identificador | Código interno do incidente |
| Detectado em | Data e hora com fuso |
| Ambiente | Desenvolvimento, homologação ou produção |
| Serviços afetados | Componentes envolvidos |
| Severidade | Crítica, alta, média ou baixa |
| Responsável | Pessoa designada |
| Impacto confirmado | Fatos verificados |
| Contenção | Ações e horários |
| Recuperação | Evidências de validação |
| Acompanhamento | Pendências e prazos |

Não realize testes intrusivos em sistemas de terceiros sem autorização. Não compartilhe dumps, tokens, credenciais ou dados pessoais em canais públicos.
