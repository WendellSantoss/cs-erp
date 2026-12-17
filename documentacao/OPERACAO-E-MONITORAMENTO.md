# operação e monitoramento

## verificações de saúde

a api disponibiliza dois endpoints distintos:

- `GET /api/v1/integridade`: confirma que o processo http está respondendo.
- `GET /api/v1/prontidão`: executa `SELECT 1` e confirma que o banco está acessível.

use `/integridade` como verificação de atividade do processo e `/prontidão` como verificação de disponibilidade para receber requisições. uma resposta `503` em `/prontidão` indica indisponibilidade da dependência de banco.

## sinais que devem ser acompanhados

- disponibilidade e latência dos endpoints.
- taxa de respostas http 4xx e 5xx.
- tempo de resposta das consultas ao banco.
- uso de cpu, memória e espaço em disco.
- falhas de migração e reinicializações dos contêineres.

## procedimento inicial de diagnóstico

1. consultar `/api/v1/integridade`.
2. consultar `/api/v1/prontidão`.
3. verificar os logs da api e do banco.
4. conferir `DATABASE_URL` e conectividade entre os serviços.
5. confirmar se as migrações foram aplicadas.
6. registrar horário, impacto, erro observado e ação executada.

não exponha segredos, tokens ou dados pessoais em logs ou relatórios de incidentes.
