# serviço de aplicação

api desenvolvida com fastapi e organizada como monólito modular.

## organização interna

- `api/`: rotas e contratos http.
- `core/`: configurações e mecanismos de segurança compartilhados.
- `db/`: conexão e gerenciamento de sessões do banco de dados.
- `modules/`: módulos de negócio separados por responsabilidade.
- `shared/`: componentes reutilizáveis entre módulos.

## instalação e execução

execute os comandos a partir da pasta principal do repositório:

```bash
pip install -e ".[dev]"
uvicorn app.main:app --app-dir backend --reload
```

## testes

```bash
pytest
```

consulte também `docs/INSTALACAO-E-EXECUCAO.md` para configurar o ambiente completo.
