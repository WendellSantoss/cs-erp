"""API transacional de compras: requisições, cotações e pedidos."""

from datetime import date
from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, require_roles
from app.db.session import get_db
from app.modules.business.models import Product, Supplier
from app.modules.enterprise.models import (
    PurchaseRequest, PurchaseRequestItem, PurchaseOrder, PurchaseOrderItem,
    SupplierQuote, SupplierQuoteItem,
)
from app.modules.platform.models import User
from app.modules.platform.service import record_audit

router = APIRouter(prefix="/purchases", tags=["Compras"])
PURCHASE_ROLES = ("administrador", "compras")


class PurchaseItemInput(BaseModel):
    product_id: int | None = None
    description: str = Field(min_length=2, max_length=240)
    quantity: Decimal = Field(gt=0, max_digits=14, decimal_places=3)
    unit_price: Decimal = Field(default=Decimal("0"), ge=0, max_digits=14, decimal_places=2)


class PurchaseRequestInput(BaseModel):
    number: str = Field(min_length=2, max_length=40, pattern=r"^[A-Za-z0-9_-]+$")
    description: str = Field(min_length=3, max_length=240)
    requested_at: date = Field(default_factory=date.today)
    needed_at: date | None = None
    notes: str | None = None
    items: list[PurchaseItemInput] = Field(min_length=1, max_length=100)

    @model_validator(mode="after")
    def validate_dates(self):
        if self.needed_at and self.needed_at < self.requested_at:
            raise ValueError("A data necessária não pode anteceder a solicitação")
        return self


class PurchaseRequestStatusInput(BaseModel):
    status: str = Field(pattern=r"^(enviada|aprovada|rejeitada|cancelada)$")


class PurchaseOrderInput(BaseModel):
    number: str = Field(min_length=2, max_length=40, pattern=r"^[A-Za-z0-9_-]+$")
    supplier_id: int
    request_id: int | None = None
    order_date: date = Field(default_factory=date.today)
    expected_date: date | None = None
    notes: str | None = None
    items: list[PurchaseItemInput] = Field(min_length=1, max_length=100)

    @model_validator(mode="after")
    def validate_dates(self):
        if self.expected_date and self.expected_date < self.order_date:
            raise ValueError("A previsão de entrega não pode anteceder o pedido")
        if any(item.product_id is None for item in self.items):
            raise ValueError("Todos os itens do pedido devem estar vinculados a um produto")
        return self


def _request_result(item: PurchaseRequest, db: Session) -> dict:
    lines = db.query(PurchaseRequestItem).filter_by(
        company_id=item.company_id, request_id=item.id
    ).order_by(PurchaseRequestItem.id).all()
    return {
        "id": item.id, "company_id": item.company_id, "number": item.number,
        "description": item.description, "status": item.status,
        "requested_at": item.requested_at, "needed_at": item.needed_at,
        "notes": item.notes, "created_at": item.created_at,
        "items": [{
            "id": line.id, "product_id": line.product_id,
            "description": line.description, "quantity": line.quantity,
            "estimated_unit_price": line.estimated_unit_price,
        } for line in lines],
    }


def _order_result(item: PurchaseOrder, db: Session) -> dict:
    supplier = db.query(Supplier).filter_by(
        id=item.supplier_id, company_id=item.company_id
    ).first()
    lines = db.query(PurchaseOrderItem).filter_by(
        company_id=item.company_id, order_id=item.id
    ).order_by(PurchaseOrderItem.id).all()
    return {
        "id": item.id, "company_id": item.company_id, "number": item.number,
        "supplier_id": item.supplier_id, "supplier_name": supplier.name if supplier else None,
        "request_id": item.request_id, "status": item.status,
        "order_date": item.order_date, "expected_date": item.expected_date,
        "total": item.total, "notes": item.notes, "created_at": item.created_at,
        "items": [{
            "id": line.id, "product_id": line.product_id,
            "description": line.description, "quantity": line.quantity,
            "received_quantity": line.received_quantity, "unit_price": line.unit_price,
        } for line in lines],
    }


@router.get("/requests")
def list_purchase_requests(
    status: str | None = Query(default=None, pattern=r"^(rascunho|enviada|aprovada|rejeitada|convertida|cancelada)$"),
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    user: User = Depends(get_current_user), db: Session = Depends(get_db),
):
    query = db.query(PurchaseRequest).filter_by(company_id=user.company_id)
    if status:
        query = query.filter(PurchaseRequest.status == status)
    items = query.order_by(PurchaseRequest.requested_at.desc(), PurchaseRequest.id.desc()).offset(offset).limit(limit).all()
    return [_request_result(item, db) for item in items]


@router.patch("/requests/{request_id}/status")
def update_purchase_request_status(
    request_id: int, payload: PurchaseRequestStatusInput, request: Request,
    user: User = Depends(require_roles(*PURCHASE_ROLES)), db: Session = Depends(get_db),
):
    item = db.query(PurchaseRequest).filter_by(
        id=request_id, company_id=user.company_id
    ).with_for_update().first()
    if item is None:
        raise HTTPException(status_code=404, detail="Requisição de compra não encontrada")
    transitions = {
        "rascunho": {"enviada", "cancelada"},
        "enviada": {"aprovada", "rejeitada", "cancelada"},
        "aprovada": {"cancelada"},
    }
    if payload.status not in transitions.get(item.status, set()):
        raise HTTPException(status_code=409, detail="Transição de situação não permitida")
    previous = item.status
    item.status = payload.status
    record_audit(
        db, company_id=user.company_id, user_id=user.id,
        action="alterar_situacao_requisicao_compra", resource="purchase_requests",
        resource_id=str(item.id), details={"de": previous, "para": item.status},
        ip_address=request.client.host if request.client else None,
    )
    db.commit()
    db.refresh(item)
    return _request_result(item, db)


@router.post("/requests", status_code=201)
def create_purchase_request(
    payload: PurchaseRequestInput, request: Request,
    user: User = Depends(require_roles(*PURCHASE_ROLES)), db: Session = Depends(get_db),
):
    product_ids = {line.product_id for line in payload.items if line.product_id is not None}
    if product_ids:
        valid_ids = {row[0] for row in db.query(Product.id).filter(
            Product.company_id == user.company_id, Product.active.is_(True),
            Product.id.in_(product_ids),
        ).all()}
        if valid_ids != product_ids:
            raise HTTPException(status_code=422, detail="Um ou mais produtos não pertencem à empresa ou estão inativos")
    item = PurchaseRequest(
        company_id=user.company_id, requester_id=user.id, number=payload.number,
        description=payload.description, requested_at=payload.requested_at,
        needed_at=payload.needed_at, notes=payload.notes, status="rascunho",
    )
    db.add(item)
    try:
        db.flush()
        for line in payload.items:
            db.add(PurchaseRequestItem(
                company_id=user.company_id, request_id=item.id,
                product_id=line.product_id, description=line.description,
                quantity=line.quantity, estimated_unit_price=line.unit_price,
            ))
        record_audit(
            db, company_id=user.company_id, user_id=user.id,
            action="criar_requisicao_compra", resource="purchase_requests",
            resource_id=str(item.id),
            details={"numero": item.number, "itens": len(payload.items)},
            ip_address=request.client.host if request.client else None,
        )
        db.commit()
        db.refresh(item)
        return _request_result(item, db)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Já existe uma requisição com esse número")


@router.get("/orders")
def list_purchase_orders(
    status: str | None = Query(default=None, pattern=r"^(rascunho|aguardando_aprovacao|aprovado|enviado|parcialmente_recebido|recebido|cancelado)$"),
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    user: User = Depends(get_current_user), db: Session = Depends(get_db),
):
    query = db.query(PurchaseOrder).filter_by(company_id=user.company_id)
    if status:
        query = query.filter(PurchaseOrder.status == status)
    items = query.order_by(PurchaseOrder.order_date.desc(), PurchaseOrder.id.desc()).offset(offset).limit(limit).all()
    return [_order_result(item, db) for item in items]


@router.post("/orders", status_code=201)
def create_purchase_order(
    payload: PurchaseOrderInput, request: Request,
    user: User = Depends(require_roles(*PURCHASE_ROLES)), db: Session = Depends(get_db),
):
    supplier = db.query(Supplier).filter_by(
        id=payload.supplier_id, company_id=user.company_id, active=True
    ).first()
    if supplier is None:
        raise HTTPException(status_code=404, detail="Fornecedor não encontrado nesta empresa")
    if payload.request_id is not None:
        purchase_request = db.query(PurchaseRequest).filter_by(
            id=payload.request_id, company_id=user.company_id
        ).with_for_update().first()
        if purchase_request is None:
            raise HTTPException(status_code=404, detail="Requisição de compra não encontrada")
        if purchase_request.status not in ("aprovada", "convertida"):
            raise HTTPException(status_code=409, detail="A requisição precisa estar aprovada")
    product_ids = {line.product_id for line in payload.items}
    products = db.query(Product).filter(
        Product.company_id == user.company_id, Product.active.is_(True),
        Product.id.in_(product_ids),
    ).all()
    products_by_id = {product.id: product for product in products}
    if set(products_by_id) != product_ids:
        raise HTTPException(status_code=422, detail="Um ou mais produtos não pertencem à empresa ou estão inativos")
    total = sum((line.quantity * line.unit_price for line in payload.items), Decimal("0"))
    order = PurchaseOrder(
        company_id=user.company_id, supplier_id=supplier.id,
        request_id=payload.request_id, buyer_id=user.id, number=payload.number,
        status="rascunho", order_date=payload.order_date,
        expected_date=payload.expected_date, total=total, notes=payload.notes,
    )
    db.add(order)
    try:
        db.flush()
        for line in payload.items:
            product = products_by_id[line.product_id]
            db.add(PurchaseOrderItem(
                company_id=user.company_id, order_id=order.id,
                product_id=product.id, description=line.description,
                quantity=line.quantity, received_quantity=Decimal("0"),
                unit_price=line.unit_price,
            ))
        if payload.request_id is not None:
            purchase_request.status = "convertida"
        record_audit(
            db, company_id=user.company_id, user_id=user.id,
            action="criar_pedido_compra", resource="purchase_orders",
            resource_id=str(order.id),
            details={"numero": order.number, "fornecedor_id": supplier.id, "total": str(total)},
            ip_address=request.client.host if request.client else None,
        )
        db.commit()
        db.refresh(order)
        return _order_result(order, db)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Já existe um pedido com esse número")


@router.get("/summary", summary="Consolidar indicadores do módulo de compras")
def purchases_summary(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Retorna contagens por situação e valor contratado da empresa autenticada."""
    request_rows = (
        db.query(PurchaseRequest.status, func.count(PurchaseRequest.id))
        .filter(PurchaseRequest.company_id == user.company_id)
        .group_by(PurchaseRequest.status)
        .all()
    )
    order_rows = (
        db.query(
            PurchaseOrder.status,
            func.count(PurchaseOrder.id),
            func.coalesce(func.sum(PurchaseOrder.total), 0),
        )
        .filter(PurchaseOrder.company_id == user.company_id)
        .group_by(PurchaseOrder.status)
        .all()
    )
    requests_by_status = {status: count for status, count in request_rows}
    orders_by_status = {
        status: {"quantidade": count, "valor_total": str(amount)}
        for status, count, amount in order_rows
    }
    total_orders = sum(count for _, count, _ in order_rows)
    total_value = sum((amount for _, _, amount in order_rows), Decimal("0"))
    return {
        "requisicoes": {
            "total": sum(requests_by_status.values()),
            "por_situacao": requests_by_status,
        },
        "pedidos": {
            "total": total_orders,
            "valor_total": str(total_value),
            "por_situacao": orders_by_status,
        },
    }
