"""Inicializa a primeira empresa e seu administrador.

Execute após aplicar as migrações:
python -m scripts.criar_administrador --nome "Empresa" --slug empresa --administrador "Nome" --email admin@empresa.com
A senha é solicitada interativamente e não deve ser passada na linha de comando.
"""
import argparse
from getpass import getpass
from app.db.session import SessionLocal
from app.modules.platform.models import Company, User
from app.core.security import hash_password
from app.modules.platform.service import assign_role

def main() -> None:
    parser = argparse.ArgumentParser(description="Inicializar empresa e administrador do CS-ERP")
    parser.add_argument("--nome", required=True)
    parser.add_argument("--slug", required=True)
    parser.add_argument("--administrador", required=True)
    parser.add_argument("--email", required=True)
    args = parser.parse_args()
    password = getpass("Senha (mínimo 12 caracteres): ")
    if len(password) < 12:
        raise SystemExit("A senha deve ter pelo menos 12 caracteres.")
    with SessionLocal() as db:
        if db.query(Company).filter(Company.slug == args.slug).first():
            raise SystemExit("Já existe uma empresa com esse identificador.")
        company = Company(name=args.nome, slug=args.slug.lower())
        db.add(company)
        db.flush()
        admin = User(company_id=company.id, name=args.administrador,
                     email=args.email.lower(), password_hash=hash_password(password))
        db.add(admin)
        db.flush()
        assign_role(db, admin, "administrador")
        db.commit()
        print(f"Empresa {company.name} e administrador {admin.email} criados.")

if __name__ == "__main__":
    main()
