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

router = APIRouter(prefix="/finance", tags=["Financeiro"])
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
        _audit(db, user, request, "criar", "conta_financeira", account.id, {"codigo": account.code})
        db.commit()
        db.refresh(account)
        return account
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Não foi possível cadastrar a conta")


@router.get("/entries", response_model=list[FinancialEntryRead])
def list_entries(entry_type: str | None = Query(default=None, pattern=r"^(pagar|receber)$"),
                 status: str | None = Query(default=None, pattern=r"^(aberto|pago|recebido|cancelado)$"),
                 due_from: date | None = None, due_to: date | None = None,
                 limit: int = Query(default=100, ge=1, le=500), offset: int = Query(default=0, ge=0),
                 user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if due_from and due_to and due_from > due_to:
        raise HTTPException(status_code=422, detail="Período de vencimento inválido")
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
        raise HTTPException(status_code=404, detail="Lançamento não encontrado")
    return entry


@router.post("/entries", response_model=FinancialEntryRead, status_code=201)
def create_entry(payload: FinancialEntryCreate, request: Request,
                 user: User = Depends(require_roles(*FINANCE_ROLES)), db: Session = Depends(get_db)):
    if payload.account_id is not None:
        account = db.query(FinancialAccount).filter_by(id=payload.account_id, company_id=user.company_id, active=True).first()
        if account is None:
            raise HTTPException(status_code=404, detail="Conta financeira não encontrada nesta empresa")
    entry = FinancialEntry(company_id=user.company_id, created_by=user.id, **payload.model_dump())
    db.add(entry)
    db.flush()
    _audit(db, user, request, "criar_lancamento", "lancamento_financeiro", entry.id,
           {"tipo": entry.entry_type, "valor": str(entry.amount), "vencimento": str(entry.due_date)})
    db.commit()
    db.refresh(entry)
    return entry


@router.post("/entries/{entry_id}/settle", response_model=FinancialEntryRead)
def settle_entry(entry_id: int, payload: FinancialSettlement, request: Request,
                 user: User = Depends(require_roles(*FINANCE_ROLES)), db: Session = Depends(get_db)):
    entry = db.query(FinancialEntry).filter_by(id=entry_id, company_id=user.company_id).with_for_update().first()
    if entry is None:
        raise HTTPException(status_code=404, detail="Lançamento não encontrado")
    if entry.status != "aberto":
        raise HTTPException(status_code=409, detail="Somente lançamentos em aberto podem ser baixados")
    entry.status = "pago" if entry.entry_type == "pagar" else "recebido"
    entry.settled_at = payload.settled_at
    _audit(db, user, request, "baixar_lancamento", "lancamento_financeiro", entry.id,
           {"situacao": entry.status, "data": str(entry.settled_at)})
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


@router.get("/aging", summary="Consultar vencimentos financeiros por faixa")
def financial_aging(
    as_of: date = Query(default_factory=date.today),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Consolida títulos em aberto por faixa de vencimento, isolados por empresa."""
    from sqlalchemy import case

    bucket = case(
        (FinancialEntry.due_date < as_of, "atrasado"),
        (FinancialEntry.due_date == as_of, "vence_hoje"),
        (FinancialEntry.due_date <= date.fromordinal(as_of.toordinal() + 7), "proximos_7_dias"),
        (FinancialEntry.due_date <= date.fromordinal(as_of.toordinal() + 30), "proximos_30_dias"),
        else_="futuro",
    ).label("faixa")
    rows = (
        db.query(
            FinancialEntry.entry_type,
            bucket,
            func.count(FinancialEntry.id),
            func.coalesce(func.sum(FinancialEntry.amount), 0),
        )
        .filter(
            FinancialEntry.company_id == user.company_id,
            FinancialEntry.status == "aberto",
        )
        .group_by(FinancialEntry.entry_type, bucket)
        .all()
    )
    names = ("atrasado", "vence_hoje", "proximos_7_dias", "proximos_30_dias", "futuro")
    result = {
        name: {
            "a_pagar": {"quantidade": 0, "valor": "0.00"},
            "a_receber": {"quantidade": 0, "valor": "0.00"},
        }
        for name in names
    }
    amounts = {name: {"pagar": Decimal("0"), "receber": Decimal("0")} for name in names}
    for entry_type, name, count, amount in rows:
        key = "a_pagar" if entry_type == "pagar" else "a_receber"
        result[name][key] = {"quantidade": count, "valor": str(amount)}
        amounts[name][entry_type] = amount
    return {
        "data_referencia": as_of.isoformat(),
        "faixas": [
            {
                "faixa": name,
                **result[name],
                "total": str(amounts[name]["pagar"] + amounts[name]["receber"]),
            }
            for name in names
        ],
    }
