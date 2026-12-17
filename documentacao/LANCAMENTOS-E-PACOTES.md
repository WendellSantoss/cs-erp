# Releases e Packages

## Releases

As versões oficiais são publicadas a partir de tags Git no padrão SemVer:

- `v0.3.0`: versão de desenvolvimento atualmente identificada no projeto.
- `v0.4.0`: próxima versão planejada, condicionada à implementação e validação dos módulos.
- `v1.0.0`: primeira versão estável, somente após validação funcional e operacional.

Para publicar uma versão:

1. Atualize `VERSION` e `CHANGELOG.md`.
2. Crie e envie uma tag anotada, por exemplo: `git tag -a v0.3.0 -m "CS-ERP v0.3.0"`.
3. Envie a tag: `git push origin v0.3.0`.
4. O fluxo `Publicar versão` cria a GitHub Release automaticamente.
5. O fluxo `Publicar imagens Docker` constrói e envia as imagens para o GHCR.

Não crie uma tag de versão estável enquanto os recursos descritos nela não estiverem implementados e testados.

## Packages

O repositório publica duas imagens:

- `ghcr.io/wendellsantoss/cs-erp-backend`
- `ghcr.io/wendellsantoss/cs-erp-frontend`

Tags geradas:

- `latest`: última execução na branch padrão.
- `vX.Y.Z`: versão correspondente à tag Git.
- `sha-<commit>`: imagem identificada pelo commit de origem.

Exemplo de download:

```bash
docker pull ghcr.io/wendellsantoss/cs-erp-backend:latest
docker pull ghcr.io/wendellsantoss/cs-erp-frontend:latest
```

As imagens são publicadas como pacotes do GitHub Container Registry. Na primeira publicação, confira a visibilidade do pacote nas configurações do GitHub Packages. Não coloque segredos, senhas ou arquivos de ambiente dentro das imagens.

## Execução

A imagem do backend precisa das variáveis de ambiente documentadas em `docs/SETUP.md`, incluindo a URL do PostgreSQL e a configuração de segurança. A imagem do frontend serve os arquivos estáticos por Nginx; configure o roteamento da API no ambiente de implantação para que as chamadas em `/api` alcancem o backend.

O Docker Compose existente continua sendo voltado ao banco de dados local. A publicação das imagens não significa que o sistema esteja pronto para produção.
