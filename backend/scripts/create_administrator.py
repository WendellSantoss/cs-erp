"""Create the first company and its administrator.

Run after applying database migrations:
python -m scripts.create_administrator --name "Company" --slug company --administrator "Name" --email admin@company.com
The password is requested interactively and must not be passed on the command line.
"""
import argparse
from getpass import getpass

from app.core.security import hash_password
from app.db.session import SessionLocal
from app.modules.platform.models import Company, User
from app.modules.platform.service import assign_role


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Initialize a CS-ERP company and administrator"
    )
    parser.add_argument("--name", required=True)
    parser.add_argument("--slug", required=True)
    parser.add_argument("--administrator", required=True)
    parser.add_argument("--email", required=True)
    args = parser.parse_args()

    password = getpass("Password (at least 12 characters): ")
    if len(password) < 12:
        raise SystemExit("Password must contain at least 12 characters.")

    with SessionLocal() as db:
        if db.query(Company).filter(Company.slug == args.slug).first():
            raise SystemExit("A company with this identifier already exists.")

        company = Company(name=args.name, slug=args.slug.lower())
        db.add(company)
        db.flush()

        admin = User(
            company_id=company.id,
            name=args.administrator,
            email=args.email.lower(),
            password_hash=hash_password(password),
        )
        db.add(admin)
        db.flush()
        assign_role(db, admin, "administrador")
        db.commit()
        print(f"Created company {company.name} and administrator {admin.email}.")


if __name__ == "__main__":
    main()
