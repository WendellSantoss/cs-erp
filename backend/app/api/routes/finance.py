from datetime import date
from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user, require_roles
from app.db.session import get_db
from app.modules.platform.models import User
from app.modules.platform.service import record_audit
from app.modules.finance.models import FinancialAccount, FinancialEntry
from app.modules.finance.schemas import FinancialAccountCreate, FinancialAccountRead, FinancialEntryCreate, FinancialEntryRead, FinancialSettlement

router = APIRouter(prefix="/finance", tags=["Finance"])
FINANCE_ROLES = ("administrador", "financeiro")


def _audit(db, user, request, action, resource, resource_id, details):
    record_audit(db, company_id=user.company_id, user_id=user.id, action=action,
                 resource=resource, resource_id=str(resource_id), details=details,
                 ip_address=request.client.host if request.client else None)


@router.get("/accounts", response_model=list[FinancialAccountRead])
def list_accounts(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(FinancialAccount).filter_by(company_id=user.company_id).order_by(FinancialAccount.name).all()


@router.post("/accounts", response_model=FinancialAccountRead, status_code=201)
def create_account(payload: FinancialAccountCreate, request: Request,
                   user: User = Depends(require_roles(*FINANCE_ROLES)), db: Session = Depends(get_db)):
    account = FinancialAccount(company_id=user.company_id, **payload.model_dump())
    db.add(account)
    try:
        db.flush()
        _audit(db, user, request, "create", "financial_account", account.id, {"code": account.code})
        db.commit()
        db.refresh(account)
        return account
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Unable to create the account.")


@router.get("/entries", response_model=list[FinancialEntryRead])
def list_entries(entry_type: str | None = Query(default=None, pattern=r"^(pagar|receber)$"),
                 status: str | None = Query(default=None, pattern=r"^(aberto|pago|recebido|cancelado)$"),
                 due_from: date | None = None, due_to: date | None = None,
                 limit: int = Query(default=100, ge=1, le=500), offset: int = Query(default=0, ge=0),
                 user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if due_from and due_to and due_from > due_to:
        raise HTTPException(status_code=422, detail="Invalid due-date range.")
    query = db.query(FinancialEntry).filter_by(company_id=user.company_id)
    if entry_type:
        query = query.filter(FinancialEntry.entry_type == entry_type)
    if status:
        query = query.filter(FinancialEntry.status == status)
    if due_from:
        query = query.filter(FinancialEntry.due_date >= due_from)
    if due_to:
        query = query.filter(FinancialEntry.due_date <= due_to)
    return query.order_by(FinancialEntry.due_date, FinancialEntry.id).offset(offset).limit(limit).all()


@router.get("/entries/{entry_id}", response_model=FinancialEntryRead)
def get_entry(entry_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    entry = db.query(FinancialEntry).filter_by(id=entry_id, company_id=user.company_id).first()
    if entry is None:
        raise HTTPException(status_code=404, detail="Entry not found.")
    return entry


@router.post("/entries", response_model=FinancialEntryRead, status_code=201)
def create_entry(payload: FinancialEntryCreate, request: Request,
                 user: User = Depends(require_roles(*FINANCE_ROLES)), db: Session = Depends(get_db)):
    if payload.account_id is not None:
        account = db.query(FinancialAccount).filter_by(id=payload.account_id, company_id=user.company_id, active=True).first()
        if account is None:
            raise HTTPException(status_code=404, detail="Financial account not found in this company.")
    entry = FinancialEntry(company_id=user.company_id, created_by=user.id, **payload.model_dump())
    db.add(entry)
    db.flush()
    _audit(db, user, request, "create_financial_entry", "financial_entry", entry.id,
           {"entry_type": entry.entry_type, "amount": str(entry.amount), "due_date": str(entry.due_date)})
    db.commit()
    db.refresh(entry)
    return entry


@router.post("/entries/{entry_id}/settle", response_model=FinancialEntryRead)
def settle_entry(entry_id: int, payload: FinancialSettlement, request: Request,
                 user: User = Depends(require_roles(*FINANCE_ROLES)), db: Session = Depends(get_db)):
    entry = db.query(FinancialEntry).filter_by(id=entry_id, company_id=user.company_id).with_for_update().first()
    if entry is None:
        raise HTTPException(status_code=404, detail="Entry not found.")
    if entry.status != "aberto":
        raise HTTPException(status_code=409, detail="Only open entries can be settled.")
    entry.status = "pago" if entry.entry_type == "pagar" else "recebido"
    entry.settled_at = payload.settled_at
    _audit(db, user, request, "settle_financial_entry", "financial_entry", entry.id,
           {"status": entry.status, "settled_at": str(entry.settled_at)})
    db.commit()
    db.refresh(entry)
    return entry


@router.get("/summary")
def financial_summary(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.query(FinancialEntry.entry_type, FinancialEntry.status,
                    func.count(FinancialEntry.id), func.coalesce(func.sum(FinancialEntry.amount), 0)).filter(
        FinancialEntry.company_id == user.company_id).group_by(FinancialEntry.entry_type, FinancialEntry.status).all()
    totals = {"a_pagar": Decimal("0"), "a_receber": Decimal("0"), "pago": Decimal("0"), "recebido": Decimal("0"), "em_aberto": 0}
    for kind, status, count, amount in rows:
        if status == "aberto":
            totals["a_pagar" if kind == "pagar" else "a_receber"] += amount
            totals["em_aberto"] += count
        elif status == "pago":
            totals["pago"] += amount
        elif status == "recebido":
            totals["recebido"] += amount
    return {key: str(value) if isinstance(value, Decimal) else value for key, value in totals.items()}
