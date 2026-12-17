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
    for product in products:
        for warehouse in warehouses:
            movements = db.query(StockMovement).filter(
                StockMovement.company_id == user.company_id,
                StockMovement.product_id == product.id,
                StockMovement.warehouse_id == warehouse.id).all()
            quantity = sum((m.quantity if m.kind in ("entrada", "ajuste") else -m.quantity for m in movements), Decimal("0"))
            if quantity != 0:
                rows.append(StockBalance(product_id=product.id, sku=product.sku,
                    product_name=product.name, warehouse_id=warehouse.id,
                    warehouse_name=warehouse.name, quantity=quantity))
    return rows

@router.get("/inventory/movements", response_model=list[MovementRead])
def list_movements(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(StockMovement).filter(StockMovement.company_id == user.company_id).order_by(StockMovement.created_at.desc()).limit(500).all()

@router.post("/inventory/movements", response_model=MovementRead, status_code=201)
def create_movement(payload: MovementCreate, request: Request,
                    user: User = Depends(require_roles("administrador", "estoque")),
                    db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == payload.product_id,
                                       Product.company_id == user.company_id, Product.active.is_(True)).first()
    warehouse = db.query(Warehouse).filter(Warehouse.id == payload.warehouse_id,
                                           Warehouse.company_id == user.company_id, Warehouse.active.is_(True)).first()
    if product is None or warehouse is None:
        raise HTTPException(status_code=404, detail="Produto ou depósito não encontrado nesta empresa")
    current = db.query(StockMovement).filter(
        StockMovement.company_id == user.company_id,
        StockMovement.product_id == product.id,
        StockMovement.warehouse_id == warehouse.id).all()
    balance = sum((m.quantity if m.kind in ("entrada", "ajuste") else -m.quantity for m in current), Decimal("0"))
    if payload.kind == "saida" and payload.quantity > balance:
        raise HTTPException(status_code=409, detail="Saldo insuficiente para realizar a saída")
    item = StockMovement(company_id=user.company_id, user_id=user.id, **payload.model_dump())
    db.add(item)
    record_audit(db, company_id=user.company_id, user_id=user.id, action=payload.kind,
                 resource="movimento_estoque", details={"produto": product.sku,
                 "deposito": warehouse.code, "quantidade": str(payload.quantity)},
                 ip_address=request.client.host if request.client else None)
    db.commit()
    db.refresh(item)
    return item
