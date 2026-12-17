from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class ContactCreate(BaseModel):
    code: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    name: str = Field(min_length=2, max_length=180)
    document: str | None = Field(default=None, max_length=24)
    email: str | None = Field(default=None, max_length=255)
    phone: str | None = Field(default=None, max_length=32)
    city: str | None = Field(default=None, max_length=100)
    state: str | None = Field(default=None, min_length=2, max_length=2)

class ContactRead(ContactCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    company_id: int
    active: bool
    created_at: datetime

class ProductCreate(BaseModel):
    sku: str = Field(min_length=1, max_length=48, pattern=r"^[A-Za-z0-9_.-]+$")
    name: str = Field(min_length=2, max_length=180)
    description: str | None = None
    unit: str = Field(default="UN", min_length=1, max_length=12)
    sale_price: Decimal = Field(default=Decimal("0"), ge=0, max_digits=14, decimal_places=2)
    cost_price: Decimal = Field(default=Decimal("0"), ge=0, max_digits=14, decimal_places=2)

class ProductRead(ProductCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    company_id: int
    active: bool
    created_at: datetime

class WarehouseCreate(BaseModel):
    code: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    name: str = Field(min_length=2, max_length=160)
    location: str | None = Field(default=None, max_length=255)

class WarehouseRead(WarehouseCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    company_id: int
    active: bool
    created_at: datetime

class MovementCreate(BaseModel):
    product_id: int
    warehouse_id: int
    kind: str = Field(pattern=r"^(entrada|saida|ajuste)$")
    quantity: Decimal = Field(gt=0, max_digits=14, decimal_places=3)
    reference: str | None = Field(default=None, max_length=80)
    notes: str | None = None

class MovementRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    company_id: int
    product_id: int
    warehouse_id: int
    user_id: int | None
    kind: str
    quantity: Decimal
    reference: str | None
    notes: str | None
    created_at: datetime

class StockBalance(BaseModel):
    product_id: int
    sku: str
    product_name: str
    warehouse_id: int
    warehouse_name: str
    quantity: Decimal
    reserved_quantity: Decimal = Decimal("0")
    available_quantity: Decimal = Decimal("0")
