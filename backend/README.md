# Backend

API FastAPI organizada como monólito modular.

- `api/`: rotas e contratos HTTP.
- `core/`: configuração e segurança transversal.
- `db/`: conexão e sessão do banco.
- `modules/`: módulos de negócio isolados.
- `shared/`: componentes reutilizáveis.

Executar na raiz:
```bash
pip install -e ".[dev]"
uvicorn app.main:app --app-dir backend --reload
```
