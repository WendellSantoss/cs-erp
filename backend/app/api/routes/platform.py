from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user, require_roles
from app.core.security import hash_password
from app.db.session import get_db
from app.modules.platform.models import Branch, Company, User
from app.modules.platform.schemas import BranchCreate, BranchRead, CompanyRead, UserCreate, UserRead
from app.modules.platform.service import assign_role, record_audit

router = APIRouter(tags=["Plataforma"])

@router.get("/companies/current", response_model=CompanyRead)
def current_company(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.get(Company, user.company_id)

@router.get("/branches", response_model=list[BranchRead])
def list_branches(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Branch).filter(Branch.company_id == user.company_id).order_by(Branch.name).all()

@router.post("/branches", response_model=BranchRead, status_code=201)
def create_branch(payload: BranchCreate, request: Request,
                  user: User = Depends(require_roles("administrador")),
                  db: Session = Depends(get_db)):
    branch = Branch(company_id=user.company_id, **payload.model_dump())
    db.add(branch)
    try:
        db.flush()
        record_audit(db, company_id=user.company_id, user_id=user.id, action="criar",
                     resource="filial", resource_id=str(branch.id), details=payload.model_dump(),
                     ip_address=request.client.host if request.client else None)
        db.commit()
        db.refresh(branch)
        return branch
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Já existe uma filial com esse código")

@router.get("/users", response_model=list[UserRead])
def list_users(user: User = Depends(require_roles("administrador")),
               db: Session = Depends(get_db)):
    users = db.query(User).filter(User.company_id == user.company_id).order_by(User.name).all()
    return [UserRead(id=item.id, company_id=item.company_id, branch_id=item.branch_id,
                     name=item.name, email=item.email, active=item.active, created_at=item.created_at,
                     roles=[role.name for role in item.roles]) for item in users]

@router.post("/users", response_model=UserRead, status_code=201)
def create_user(payload: UserCreate, request: Request,
                admin: User = Depends(require_roles("administrador")),
                db: Session = Depends(get_db)):
    if payload.branch_id is not None:
        branch = db.query(Branch).filter(Branch.id == payload.branch_id,
                                         Branch.company_id == admin.company_id).first()
        if branch is None:
            raise HTTPException(status_code=404, detail="Filial não encontrada nesta empresa")
    data = payload.model_dump()
    role_name = data.pop("role")
    password = data.pop("password")
    data["email"] = str(data["email"]).lower()
    new_user = User(company_id=admin.company_id, password_hash=hash_password(password), **data)
    db.add(new_user)
    try:
        db.flush()
        assign_role(db, new_user, role_name)
        record_audit(db, company_id=admin.company_id, user_id=admin.id, action="criar",
                     resource="usuario", resource_id=str(new_user.id),
                     details={"email": new_user.email, "papel": role_name},
                     ip_address=request.client.host if request.client else None)
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Já existe um usuário com esse e-mail")
    return UserRead(id=new_user.id, company_id=new_user.company_id, branch_id=new_user.branch_id,
                    name=new_user.name, email=new_user.email, active=new_user.active,
                    created_at=new_user.created_at, roles=[role.name for role in new_user.roles])
