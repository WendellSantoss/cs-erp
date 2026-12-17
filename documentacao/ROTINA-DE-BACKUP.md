# rotina de cópia de segurança e restauração

## objetivo

estabelecer uma rotina mínima para proteger os dados do cs-erp. os comandos abaixo são referências operacionais e devem ser ajustados ao ambiente de implantação.

## cópia de segurança do postgresql

com acesso ao serviço postgresql e às ferramentas oficiais instaladas, execute:

    pg_dump --format=custom --no-owner --file=cs-erp-$(date +%f).dump "$database_url"

armazene o arquivo em local separado do servidor principal, com acesso restrito e criptografia em repouso. não versione cópia de seguranças no git.

## restauração

crie primeiro um banco de destino isolado e valide a compatibilidade da versão do postgresql. em seguida:

    pg_restore --clean --if-exists --no-owner --dbname="$database_url_restauracao" cs-erp-cópia de segurança.dump

a opção `--clean` remove objetos existentes no destino e não deve ser usada sem confirmação do banco selecionado.

## verificações obrigatórias

- registrar data, responsável, tamanho e resultado do cópia de segurança.
- monitorar falhas e espaço disponível.
- testar restaurações periodicamente.
- definir objetivos de recuperação (rpo e rto) com os responsáveis pelo negócio.
- restringir acesso aos arquivos e nunca armazenar senhas no histórico do terminal ou no repositório.

um cópia de segurança só deve ser considerado confiável depois de uma restauração de teste bem-sucedida.
