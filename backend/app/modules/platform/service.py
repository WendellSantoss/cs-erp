import json
from sqlalchemy.orm import Session
from app.modules.platform.models import AuditLog, Role, User

def record_audit(db: Session, *, company_id: int, user_id: int | None, action: str,
                 resource: str, resource_id: str | None = None, details: dict | None = None,
                 ip_address: str | None = None) -> None:
    db.add(AuditLog(company_id=company_id, user_id=user_id, action=action, resource=resource,
                    resource_id=resource_id, details=json.dumps(details or {}, ensure_ascii=False),
                    ip_address=ip_address))

def assign_role(db: Session, user: User, role_name: str) -> None:
    role = db.query(Role).filter(Role.company_id == user.company_id, Role.name == role_name).first()
    if role is None:
        role = Role(company_id=user.company_id, name=role_name,
                    description="Papel de acesso da plataforma")
        db.add(role)
        db.flush()
    if role not in user.roles:
        user.roles.append(role)
