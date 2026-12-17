# Rotina de cópia de segurança e restauração

## Objetivo

Estabelecer uma rotina mínima para proteger os dados do CS-ERP. Os comandos abaixo são referências operacionais e devem ser ajustados ao ambiente de implantação.

## Cópia de segurança do PostgreSQL

Com acesso ao serviço PostgreSQL e às ferramentas oficiais instaladas, execute:

    pg_dump --format=custom --no-owner --file=cs-erp-$(date +%F).dump "$DATABASE_URL"

Armazene o arquivo em local separado do servidor principal, com acesso restrito e criptografia em repouso. Não versione cópia de seguranças no Git.

## Restauração

Crie primeiro um banco de destino isolado e valide a compatibilidade da versão do PostgreSQL. Em seguida:

    pg_restore --clean --if-exists --no-owner --dbname="$DATABASE_URL_RESTAURACAO" cs-erp-cópia de segurança.dump

A opção `--clean` remove objetos existentes no destino e não deve ser usada sem confirmação do banco selecionado.

## Verificações obrigatórias

- Registrar data, responsável, tamanho e resultado do cópia de segurança.
- Monitorar falhas e espaço disponível.
- Testar restaurações periodicamente.
- Definir objetivos de recuperação (RPO e RTO) com os responsáveis pelo negócio.
- Restringir acesso aos arquivos e nunca armazenar senhas no histórico do terminal ou no repositório.

Um cópia de segurança só deve ser considerado confiável depois de uma restauração de teste bem-sucedida.
