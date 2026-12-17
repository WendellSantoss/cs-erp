from datetime import date
from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user, require_roles
from app.db.session import get_db
from app.modules.platform.models import User
from app.modules.platform.service import record_audit
from app.modules.business.models import Customer, Supplier, Product, Warehouse, StockMovement
from app.modules.operations.models import ERPRecord
from app.modules.business.schemas import ContactCreate, ContactRead, ProductCreate, ProductRead, WarehouseCreate, WarehouseRead, MovementCreate, MovementRead, StockBalance

router = APIRouter(tags=["Cadastros e estoque"])

def _create_contact(model, payload, user, db, request):
    item = model(company_id=user.company_id, **payload.model_dump())
    db.add(item)
    try:
        db.flush()
        record_audit(db, company_id=user.company_id, user_id=user.id, action="criar",
                     resource=model.__tablename__, resource_id=str(item.id),
                     details={"codigo": item.code, "nome": item.name},
                     ip_address=request.client.host if request.client else None)
        db.commit()
        db.refresh(item)
        return item
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Já existe um cadastro com esse código")

@router.get("/customers", response_model=list[ContactRead])
def list_customers(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Customer).filter(Customer.company_id == user.company_id).order_by(Customer.name).all()

@router.post("/customers", response_model=ContactRead, status_code=201)
def create_customer(payload: ContactCreate, request: Request,
                    user: User = Depends(require_roles("administrador", "comercial")),
                    db: Session = Depends(get_db)):
    return _create_contact(Customer, payload, user, db, request)

@router.get("/suppliers", response_model=list[ContactRead])
def list_suppliers(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Supplier).filter(Supplier.company_id == user.company_id).order_by(Supplier.name).all()

@router.post("/suppliers", response_model=ContactRead, status_code=201)
def create_supplier(payload: ContactCreate, request: Request,
                    user: User = Depends(require_roles("administrador", "compras")),
                    db: Session = Depends(get_db)):
    return _create_contact(Supplier, payload, user, db, request)

@router.get("/products", response_model=list[ProductRead])
def list_products(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Product).filter(Product.company_id == user.company_id).order_by(Product.name).all()

@router.post("/products", response_model=ProductRead, status_code=201)
def create_product(payload: ProductCreate, request: Request,
                   user: User = Depends(require_roles("administrador", "estoque")),
                   db: Session = Depends(get_db)):
    item = Product(company_id=user.company_id, **payload.model_dump())
    db.add(item)
    try:
        db.flush()
        record_audit(db, company_id=user.company_id, user_id=user.id, action="criar",
                     resource="produto", resource_id=str(item.id), details={"sku": item.sku, "nome": item.name},
                     ip_address=request.client.host if request.client else None)
        db.commit()
        db.refresh(item)
        return item
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Já existe um produto com esse SKU")

@router.get("/warehouses", response_model=list[WarehouseRead])
def list_warehouses(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Warehouse).filter(Warehouse.company_id == user.company_id).order_by(Warehouse.name).all()

@router.post("/warehouses", response_model=WarehouseRead, status_code=201)
def create_warehouse(payload: WarehouseCreate, request: Request,
                     user: User = Depends(require_roles("administrador", "estoque")),
                     db: Session = Depends(get_db)):
    item = Warehouse(company_id=user.company_id, **payload.model_dump())
    db.add(item)
    try:
        db.flush()
        record_audit(db, company_id=user.company_id, user_id=user.id, action="criar",
                     resource="deposito", resource_id=str(item.id), details=payload.model_dump(),
                     ip_address=request.client.host if request.client else None)
        db.commit()
        db.refresh(item)
        return item
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Já existe um depósito com esse código")

@router.get("/inventory/stock", response_model=list[StockBalance])
def stock_balance(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    products = db.query(Product).filter(Product.company_id == user.company_id).all()
    warehouses = db.query(Warehouse).filter(Warehouse.company_id == user.company_id).all()
    rows = []
    reservations = db.query(ERPRecord).filter_by(
        company_id=user.company_id, module="estoque", entity="reservas", status="ativo"
    ).all()
    reserved_by_location = {}
    for reservation in reservations:
        key = (int(reservation.data.get("produto_id", -1)), int(reservation.data.get("deposito_id", -1)))
        reserved_by_location[key] = reserved_by_location.get(key, Decimal("0")) + Decimal(str(reservation.data.get("quantidade", "0")))
    for product in products:
        for warehouse in warehouses:
            movements = db.query(StockMovement).filter(
                StockMovement.company_id == user.company_id,
                StockMovement.product_id == product.id,
                StockMovement.warehouse_id == warehouse.id).all()
            quantity = sum((m.quantity if m.kind in ("entrada", "ajuste") else -m.quantity for m in movements), Decimal("0"))
            reserved = reserved_by_location.get((product.id, warehouse.id), Decimal("0"))
            if quantity != 0 or reserved != 0:
                rows.append(StockBalance(product_id=product.id, sku=product.sku,
                    product_name=product.name, warehouse_id=warehouse.id,
                    warehouse_name=warehouse.name, quantity=quantity,
                    reserved_quantity=reserved, available_quantity=quantity-reserved))
    return rows

@router.get("/inventory/movements", response_model=list[MovementRead])
def list_movements(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(StockMovement).filter(StockMovement.company_id == user.company_id).order_by(StockMovement.created_at.desc()).limit(500).all()

@router.post("/inventory/movements", response_model=MovementRead, status_code=201)
def create_movement(payload: MovementCreate, request: Request,
                    user: User = Depends(require_roles("administrador", "estoque")),
                    db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == payload.product_id,
                                       Product.company_id == user.company_id, Product.active.is_(True)).with_for_update().first()
    warehouse = db.query(Warehouse).filter(Warehouse.id == payload.warehouse_id,
                                           Warehouse.company_id == user.company_id, Warehouse.active.is_(True)).with_for_update().first()
    if product is None or warehouse is None:
        raise HTTPException(status_code=404, detail="Produto ou depósito não encontrado nesta empresa")
    current = db.query(StockMovement).filter(
        StockMovement.company_id == user.company_id,
        StockMovement.product_id == product.id,
        StockMovement.warehouse_id == warehouse.id).all()
    balance = sum((m.quantity if m.kind in ("entrada", "ajuste") else -m.quantity for m in current), Decimal("0"))
    reservations = db.query(ERPRecord).filter_by(
        company_id=user.company_id, module="estoque", entity="reservas", status="ativo"
    ).all()
    reserved = sum((Decimal(str(row.data.get("quantidade", "0")))
                    for row in reservations
                    if int(row.data.get("produto_id", -1)) == product.id
                    and int(row.data.get("deposito_id", -1)) == warehouse.id), Decimal("0"))
    if payload.kind == "saida" and payload.quantity > balance - reserved:
        raise HTTPException(status_code=409, detail="Saldo disponível insuficiente após considerar reservas")
    item = StockMovement(company_id=user.company_id, user_id=user.id, **payload.model_dump())
    db.add(item)
    record_audit(db, company_id=user.company_id, user_id=user.id, action=payload.kind,
                 resource="movimento_estoque", details={"produto": product.sku,
                 "deposito": warehouse.code, "quantidade": str(payload.quantity)},
                 ip_address=request.client.host if request.client else None)
    db.commit()
    db.refresh(item)
    return item

@router.get("/inventory/movements/summary", summary="Consolidar movimentações de estoque")
def movement_summary(
    date_from: date | None = None,
    date_to: date | None = None,
    product_id: int | None = None,
    warehouse_id: int | None = None,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if date_from and date_to and date_from > date_to:
        raise HTTPException(status_code=422, detail="Período de movimentação inválido")
    query = db.query(
        StockMovement.kind, func.count(StockMovement.id),
        func.coalesce(func.sum(StockMovement.quantity), 0),
    ).filter(StockMovement.company_id == user.company_id)
    if date_from:
        query = query.filter(func.date(StockMovement.created_at) >= date_from)
    if date_to:
        query = query.filter(func.date(StockMovement.created_at) <= date_to)
    if product_id is not None:
        query = query.filter(StockMovement.product_id == product_id)
    if warehouse_id is not None:
        query = query.filter(StockMovement.warehouse_id == warehouse_id)
    rows = query.group_by(StockMovement.kind).all()
    totals = {kind: {"quantidade_movimentos": count, "quantidade_produtos": str(quantity)}
              for kind, count, quantity in rows}
    return {"por_tipo": totals, "total_movimentos": sum(x["quantidade_movimentos"] for x in totals.values()),
            "filtros": {"data_inicial": date_from, "data_final": date_to,
                        "produto_id": product_id, "deposito_id": warehouse_id}}
