# Qualidade e testes

Este documento descreve as verificações automatizadas do CS-ERP e os comandos para executá-las localmente.

## Verificações da integração contínua

A rotina `.github/workflows/ci.yml` executa dois trabalhos independentes:

### Servidor

- Prepara Python 3.12.
- Instala as dependências de desenvolvimento declaradas em `pyproject.toml`.
- Verifica a compilação dos arquivos Python.
- Inicializa um PostgreSQL 16 descartável para a execução.
- Aplica todas as migrações do Alembic no banco de testes.
- Executa a suíte Pytest.

### Interface

- Prepara Node.js 22.
- Instala as dependências do projeto.
- Executa os testes automatizados com Vitest.
- Compila a aplicação com TypeScript e Vite.

## Execução local

Na raiz do repositório, instale as dependências do servidor:

```bash
pip install -e ".[dev]"
```

Configure `DATABASE_URL` para apontar para um PostgreSQL de desenvolvimento e aplique as migrações:

```bash
alembic -c servidor/alembic.ini upgrade head
pytest -q
```

Para validar o interface:

```bash
cd interface
npm install
npm test
npm run build
```

## Boas práticas

1. Crie uma ramificação para cada correção ou melhoria.
2. Inclua testes para novas regras de negócio e correções de defeitos.
3. Não use dados reais, credenciais ou segredos nos testes.
4. Execute as migrações em um banco descartável antes de propor alterações de esquema.
5. Atualize a documentação quando mudar comandos, endpoints ou comportamento.

> A aprovação da integração contínua comprova apenas as verificações automatizadas configuradas. Ela não substitui testes de aceitação, revisão de segurança, testes de carga ou validação em ambiente de produção.
