# Serviço de aplicação

API desenvolvida com FastAPI e organizada como monólito modular.

## Organização interna

- `api/`: rotas e contratos HTTP.
- `core/`: configurações e mecanismos de segurança compartilhados.
- `db/`: conexão e gerenciamento de sessões do banco de dados.
- `modules/`: módulos de negócio separados por responsabilidade.
- `shared/`: componentes reutilizáveis entre módulos.

## Instalação e execução

Execute os comandos a partir da pasta principal do repositório:

```bash
pip install -e ".[dev]"
uvicorn app.main:app --app-dir backend --reload
```

## Testes

```bash
pytest
```

Consulte também `docs/INSTALACAO-E-EXECUCAO.md` para configurar o ambiente completo.
