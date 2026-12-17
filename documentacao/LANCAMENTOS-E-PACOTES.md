# releases e packages

## releases

as versões oficiais são publicadas a partir de tags git no padrão semver:

- `v0.3.0`: versão de desenvolvimento atualmente identificada no projeto.
- `v0.4.0`: próxima versão planejada, condicionada à implementação e validação dos módulos.
- `v1.0.0`: primeira versão estável, somente após validação funcional e operacional.

para publicar uma versão:

1. atualize `VERSION` e `CHANGELOG.md`.
2. crie e envie uma tag anotada, por exemplo: `git tag -a v0.3.0 -m "CS-ERP v0.3.0"`.
3. envie a tag: `git push origin v0.3.0`.
4. o fluxo `Publicar versão` cria a github release automaticamente.
5. o fluxo `Publicar imagens Docker` constrói e envia as imagens para o ghcr.

não crie uma tag de versão estável enquanto os recursos descritos nela não estiverem implementados e testados.

## packages

o repositório publica duas imagens:

- `ghcr.io/wendellsantoss/cs-erp-backend`
- `ghcr.io/wendellsantoss/cs-erp-frontend`

tags geradas:

- `latest`: última execução na branch padrão.
- `vX.Y.Z`: versão correspondente à tag git.
- `sha-<commit>`: imagem identificada pelo commit de origem.

exemplo de download:

```bash
docker pull ghcr.io/wendellsantoss/cs-erp-backend:latest
docker pull ghcr.io/wendellsantoss/cs-erp-frontend:latest
```

as imagens são publicadas como pacotes do github container registry. na primeira publicação, confira a visibilidade do pacote nas configurações do github packages. não coloque segredos, senhas ou arquivos de ambiente dentro das imagens.

## execução

a imagem do backend precisa das variáveis de ambiente documentadas em `docs/SETUP.md`, incluindo a url do postgresql e a configuração de segurança. a imagem do frontend serve os arquivos estáticos por nginx; configure o roteamento da api no ambiente de implantação para que as chamadas em `/api` alcancem o backend.

o docker compose existente continua sendo voltado ao banco de dados local. a publicação das imagens não significa que o sistema esteja pronto para produção.
