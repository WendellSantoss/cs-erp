# qualidade e testes

este documento descreve as verificações automatizadas do cs-erp e os comandos para executá-las localmente.

## verificações da integração contínua

a rotina `.github/workflows/ci.yml` executa dois trabalhos independentes:

### servidor

- prepara python 3.12.
- instala as dependências de desenvolvimento declaradas em `pyproject.toml`.
- verifica a compilação dos arquivos python.
- inicializa um postgresql 16 descartável para a execução.
- aplica todas as migrações do alembic no banco de testes.
- executa a suíte pytest.

### interface

- prepara node.js 22.
- instala as dependências do projeto.
- executa os testes automatizados com vitest.
- compila a aplicação com typescript e vite.

## execução local

na raiz do repositório, instale as dependências do servidor:

```bash
pip install -e ".[dev]"
```

configure `DATABASE_URL` para apontar para um postgresql de desenvolvimento e aplique as migrações:

```bash
alembic -c servidor/alembic.ini upgrade head
pytest -q
```

para validar o interface:

```bash
cd interface
npm install
npm test
npm run build
```

## boas práticas

1. crie uma ramificação para cada correção ou melhoria.
2. inclua testes para novas regras de negócio e correções de defeitos.
3. não use dados reais, credenciais ou segredos nos testes.
4. execute as migrações em um banco descartável antes de propor alterações de esquema.
5. atualize a documentação quando mudar comandos, endpoints ou comportamento.

> a aprovação da integração contínua comprova apenas as verificações automatizadas configuradas. ela não substitui testes de aceitação, revisão de segurança, testes de carga ou validação em ambiente de produção.
