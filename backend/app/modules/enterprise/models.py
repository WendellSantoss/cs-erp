"""Modelos relacionais dos oito domínios empresariais do CS-ERP."""
from datetime import date, datetime
from decimal import Decimal
from sqlalchemy import Boolean, CheckConstraint, Date, DateTime, ForeignKey, Index, Integer, JSON, Numeric, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class TenantRecord:
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

# COMPRAS
class PurchaseRequest(TenantRecord, Base):
    __tablename__="purchase_requests"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_purchase_requests_number"),)
    branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    requester_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    description:Mapped[str]=mapped_column(String(240),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="rascunho",nullable=False)
    requested_at:Mapped[date]=mapped_column(Date,nullable=False)
    needed_at:Mapped[date|None]=mapped_column(Date)
    notes:Mapped[str|None]=mapped_column(Text)

class PurchaseRequestItem(TenantRecord, Base):
    __tablename__="purchase_request_items"
    request_id:Mapped[int]=mapped_column(ForeignKey("purchase_requests.id",ondelete="CASCADE"),index=True)
    product_id:Mapped[int|None]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    description:Mapped[str]=mapped_column(String(240),nullable=False)
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    estimated_unit_price:Mapped[Decimal]=mapped_column(Numeric(14,2),default=0,nullable=False)
    __table_args__=(CheckConstraint("quantity>0 AND estimated_unit_price>=0",name="ck_purchase_request_item_values"),)

class PurchaseOrder(TenantRecord, Base):
    __tablename__="purchase_orders"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_purchase_orders_number"),CheckConstraint("total>=0",name="ck_purchase_orders_total"))
    branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    supplier_id:Mapped[int]=mapped_column(ForeignKey("suppliers.id",ondelete="RESTRICT"),index=True)
    request_id:Mapped[int|None]=mapped_column(ForeignKey("purchase_requests.id",ondelete="SET NULL"))
    buyer_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="rascunho",nullable=False)
    order_date:Mapped[date]=mapped_column(Date,nullable=False)
    expected_date:Mapped[date|None]=mapped_column(Date)
    total:Mapped[Decimal]=mapped_column(Numeric(16,2),default=0,nullable=False)
    notes:Mapped[str|None]=mapped_column(Text)

class PurchaseOrderItem(TenantRecord, Base):
    __tablename__="purchase_order_items"
    order_id:Mapped[int]=mapped_column(ForeignKey("purchase_orders.id",ondelete="CASCADE"),index=True)
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    description:Mapped[str]=mapped_column(String(240),nullable=False)
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    received_quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),default=0,nullable=False)
    unit_price:Mapped[Decimal]=mapped_column(Numeric(14,2),nullable=False)
    __table_args__=(CheckConstraint("quantity>0 AND received_quantity>=0 AND received_quantity<=quantity AND unit_price>=0",name="ck_purchase_order_item_values"),)

class GoodsReceipt(TenantRecord, Base):
    __tablename__="goods_receipts"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_goods_receipts_number"),)
    purchase_order_id:Mapped[int]=mapped_column(ForeignKey("purchase_orders.id",ondelete="RESTRICT"),index=True)
    warehouse_id:Mapped[int]=mapped_column(ForeignKey("warehouses.id",ondelete="RESTRICT"))
    received_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    received_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    status:Mapped[str]=mapped_column(String(20),default="conferido",nullable=False)
    notes:Mapped[str|None]=mapped_column(Text)

class GoodsReceiptItem(TenantRecord, Base):
    __tablename__="goods_receipt_items"
    receipt_id:Mapped[int]=mapped_column(ForeignKey("goods_receipts.id",ondelete="CASCADE"),index=True)
    purchase_order_item_id:Mapped[int]=mapped_column(ForeignKey("purchase_order_items.id",ondelete="RESTRICT"))
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    lot_number:Mapped[str|None]=mapped_column(String(80))
    expiry_date:Mapped[date|None]=mapped_column(Date)
    __table_args__=(CheckConstraint("quantity>0",name="ck_goods_receipt_item_quantity"),)

# VENDAS
class SalesOpportunity(TenantRecord, Base):
    __tablename__="sales_opportunities"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_sales_opportunities_code"),CheckConstraint("estimated_value>=0",name="ck_sales_opportunity_value"))
    customer_id:Mapped[int|None]=mapped_column(ForeignKey("customers.id",ondelete="SET NULL"),index=True)
    owner_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    code:Mapped[str]=mapped_column(String(40),nullable=False)
    title:Mapped[str]=mapped_column(String(180),nullable=False)
    stage:Mapped[str]=mapped_column(String(24),default="prospeccao",nullable=False)
    estimated_value:Mapped[Decimal]=mapped_column(Numeric(16,2),default=0,nullable=False)
    expected_close_date:Mapped[date|None]=mapped_column(Date)
    lost_reason:Mapped[str|None]=mapped_column(String(240))

class SalesOrder(TenantRecord, Base):
    __tablename__="sales_orders"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_sales_orders_number"),CheckConstraint("total>=0",name="ck_sales_orders_total"))
    branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    customer_id:Mapped[int]=mapped_column(ForeignKey("customers.id",ondelete="RESTRICT"),index=True)
    opportunity_id:Mapped[int|None]=mapped_column(ForeignKey("sales_opportunities.id",ondelete="SET NULL"))
    seller_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="rascunho",nullable=False)
    order_date:Mapped[date]=mapped_column(Date,nullable=False)
    promised_date:Mapped[date|None]=mapped_column(Date)
    total:Mapped[Decimal]=mapped_column(Numeric(16,2),default=0,nullable=False)
    notes:Mapped[str|None]=mapped_column(Text)

class SalesOrderItem(TenantRecord, Base):
    __tablename__="sales_order_items"
    order_id:Mapped[int]=mapped_column(ForeignKey("sales_orders.id",ondelete="CASCADE"),index=True)
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    description:Mapped[str]=mapped_column(String(240),nullable=False)
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    unit_price:Mapped[Decimal]=mapped_column(Numeric(14,2),nullable=False)
    discount:Mapped[Decimal]=mapped_column(Numeric(14,2),default=0,nullable=False)
    __table_args__=(CheckConstraint("quantity>0 AND unit_price>=0 AND discount>=0",name="ck_sales_order_item_values"),)

class SalesInvoice(TenantRecord, Base):
    __tablename__="sales_invoices"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_sales_invoices_number"),CheckConstraint("total>=0",name="ck_sales_invoices_total"))
    sales_order_id:Mapped[int]=mapped_column(ForeignKey("sales_orders.id",ondelete="RESTRICT"),index=True)
    customer_id:Mapped[int]=mapped_column(ForeignKey("customers.id",ondelete="RESTRICT"))
    number:Mapped[str]=mapped_column(String(48),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="rascunho",nullable=False)
    issue_date:Mapped[date]=mapped_column(Date,nullable=False)
    due_date:Mapped[date|None]=mapped_column(Date)
    total:Mapped[Decimal]=mapped_column(Numeric(16,2),nullable=False)
    external_key:Mapped[str|None]=mapped_column(String(80))
    notes:Mapped[str|None]=mapped_column(Text)

# LOGÍSTICA
class FleetVehicle(TenantRecord, Base):
    __tablename__="fleet_vehicles"
    __table_args__=(UniqueConstraint("company_id","plate",name="uq_fleet_vehicles_plate"),)
    branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    plate:Mapped[str]=mapped_column(String(12),nullable=False)
    description:Mapped[str]=mapped_column(String(160),nullable=False)
    vehicle_type:Mapped[str]=mapped_column(String(40),nullable=False)
    capacity_kg:Mapped[Decimal|None]=mapped_column(Numeric(12,3))
    active:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)

class Delivery(TenantRecord, Base):
    __tablename__="deliveries"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_deliveries_number"),)
    sales_order_id:Mapped[int|None]=mapped_column(ForeignKey("sales_orders.id",ondelete="SET NULL"),index=True)
    vehicle_id:Mapped[int|None]=mapped_column(ForeignKey("fleet_vehicles.id",ondelete="SET NULL"))
    driver_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="planejada",nullable=False)
    planned_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    dispatched_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    delivered_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    destination:Mapped[str]=mapped_column(String(300),nullable=False)
    recipient:Mapped[str|None]=mapped_column(String(160))

class DeliveryItem(TenantRecord, Base):
    __tablename__="delivery_items"
    delivery_id:Mapped[int]=mapped_column(ForeignKey("deliveries.id",ondelete="CASCADE"),index=True)
    sales_order_item_id:Mapped[int|None]=mapped_column(ForeignKey("sales_order_items.id",ondelete="SET NULL"))
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    __table_args__=(CheckConstraint("quantity>0",name="ck_delivery_item_quantity"),)

class DeliveryOccurrence(TenantRecord, Base):
    __tablename__="delivery_occurrences"
    delivery_id:Mapped[int]=mapped_column(ForeignKey("deliveries.id",ondelete="CASCADE"),index=True)
    reported_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    occurrence_type:Mapped[str]=mapped_column(String(40),nullable=False)
    description:Mapped[str]=mapped_column(Text,nullable=False)
    occurred_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    resolved_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))

# AGRICULTURA
class FarmProperty(TenantRecord, Base):
    __tablename__="farm_properties"
    __table_args__=(UniqueConstraint("company_id","registration_code",name="uq_farm_properties_registration"),CheckConstraint("total_area_hectares>0",name="ck_farm_property_area"))
    name:Mapped[str]=mapped_column(String(160),nullable=False)
    registration_code:Mapped[str]=mapped_column(String(60),nullable=False)
    city:Mapped[str]=mapped_column(String(100),nullable=False)
    state:Mapped[str]=mapped_column(String(2),nullable=False)
    total_area_hectares:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    active:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)

class FarmPlot(TenantRecord, Base):
    __tablename__="farm_plots"
    __table_args__=(UniqueConstraint("company_id","property_id","code",name="uq_farm_plots_code"),CheckConstraint("area_hectares>0",name="ck_farm_plot_area"))
    property_id:Mapped[int]=mapped_column(ForeignKey("farm_properties.id",ondelete="CASCADE"),index=True)
    code:Mapped[str]=mapped_column(String(40),nullable=False)
    name:Mapped[str]=mapped_column(String(140),nullable=False)
    area_hectares:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    soil_type:Mapped[str|None]=mapped_column(String(80))

class CropSeason(TenantRecord, Base):
    __tablename__="crop_seasons"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_crop_seasons_code"),)
    plot_id:Mapped[int]=mapped_column(ForeignKey("farm_plots.id",ondelete="RESTRICT"),index=True)
    code:Mapped[str]=mapped_column(String(40),nullable=False)
    crop:Mapped[str]=mapped_column(String(100),nullable=False)
    variety:Mapped[str|None]=mapped_column(String(100))
    status:Mapped[str]=mapped_column(String(24),default="planejada",nullable=False)
    planting_date:Mapped[date|None]=mapped_column(Date)
    expected_harvest_date:Mapped[date|None]=mapped_column(Date)
    actual_harvest_date:Mapped[date|None]=mapped_column(Date)
    expected_yield:Mapped[Decimal|None]=mapped_column(Numeric(14,3))

class FieldActivity(TenantRecord, Base):
    __tablename__="field_activities"
    season_id:Mapped[int]=mapped_column(ForeignKey("crop_seasons.id",ondelete="CASCADE"),index=True)
    responsible_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL"))
    activity_type:Mapped[str]=mapped_column(String(60),nullable=False)
    description:Mapped[str]=mapped_column(Text,nullable=False)
    scheduled_date:Mapped[date]=mapped_column(Date,nullable=False)
    completed_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    status:Mapped[str]=mapped_column(String(20),default="pendente",nullable=False)

class Harvest(TenantRecord, Base):
    __tablename__="harvests"
    __table_args__=(CheckConstraint("quantity>0",name="ck_harvest_quantity"),)
    season_id:Mapped[int]=mapped_column(ForeignKey("crop_seasons.id",ondelete="RESTRICT"),index=True)
    harvested_at:Mapped[date]=mapped_column(Date,nullable=False)
    quantity:Mapped[Decimal]=mapped_column(Numeric(16,3),nullable=False)
    unit:Mapped[str]=mapped_column(String(12),default="kg",nullable=False)
    quality_grade:Mapped[str|None]=mapped_column(String(40))
    notes:Mapped[str|None]=mapped_column(Text)

# INDÚSTRIA
class ProductionOrder(TenantRecord, Base):
    __tablename__="production_orders"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_production_orders_number"),CheckConstraint("planned_quantity>0 AND produced_quantity>=0",name="ck_production_order_quantities"))
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    warehouse_id:Mapped[int|None]=mapped_column(ForeignKey("warehouses.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="planejada",nullable=False)
    planned_quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    produced_quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),default=0,nullable=False)
    started_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    finished_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))

class ProductionMaterial(TenantRecord, Base):
    __tablename__="production_materials"
    __table_args__=(CheckConstraint("planned_quantity>0 AND consumed_quantity>=0",name="ck_production_material_quantities"),)
    order_id:Mapped[int]=mapped_column(ForeignKey("production_orders.id",ondelete="CASCADE"),index=True)
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    planned_quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    consumed_quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),default=0,nullable=False)

class QualityInspection(TenantRecord, Base):
    __tablename__="quality_inspections"
    __table_args__=(CheckConstraint("inspected_quantity>0 AND rejected_quantity>=0 AND rejected_quantity<=inspected_quantity",name="ck_quality_inspection_quantities"),)
    order_id:Mapped[int]=mapped_column(ForeignKey("production_orders.id",ondelete="RESTRICT"),index=True)
    inspector_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL"))
    inspected_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    result:Mapped[str]=mapped_column(String(20),nullable=False)
    inspected_quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    rejected_quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),default=0,nullable=False)
    notes:Mapped[str|None]=mapped_column(Text)

# RH
class Department(TenantRecord, Base):
    __tablename__="departments"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_departments_code"),)
    code:Mapped[str]=mapped_column(String(32),nullable=False)
    name:Mapped[str]=mapped_column(String(120),nullable=False)
    manager_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL",use_alter=True,name="fk_departments_manager_employee"))
    active:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)

class Employee(TenantRecord, Base):
    __tablename__="employees"
    __table_args__=(UniqueConstraint("company_id","registration_number",name="uq_employees_registration"),)
    branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    department_id:Mapped[int|None]=mapped_column(ForeignKey("departments.id",ondelete="SET NULL"),index=True)
    user_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    registration_number:Mapped[str]=mapped_column(String(40),nullable=False)
    full_name:Mapped[str]=mapped_column(String(180),nullable=False)
    email:Mapped[str|None]=mapped_column(String(255))
    phone:Mapped[str|None]=mapped_column(String(32))
    job_title:Mapped[str]=mapped_column(String(120),nullable=False)
    admission_date:Mapped[date]=mapped_column(Date,nullable=False)
    termination_date:Mapped[date|None]=mapped_column(Date)
    status:Mapped[str]=mapped_column(String(20),default="ativo",nullable=False)

class EmployeeContract(TenantRecord, Base):
    __tablename__="employee_contracts"
    __table_args__=(CheckConstraint("salary>=0",name="ck_employee_contract_salary"),)
    employee_id:Mapped[int]=mapped_column(ForeignKey("employees.id",ondelete="CASCADE"),index=True)
    contract_type:Mapped[str]=mapped_column(String(40),nullable=False)
    start_date:Mapped[date]=mapped_column(Date,nullable=False)
    end_date:Mapped[date|None]=mapped_column(Date)
    salary:Mapped[Decimal]=mapped_column(Numeric(14,2),nullable=False)
    workload_hours:Mapped[Decimal|None]=mapped_column(Numeric(6,2))
    status:Mapped[str]=mapped_column(String(20),default="vigente",nullable=False)

class Training(TenantRecord, Base):
    __tablename__="trainings"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_trainings_code"),)
    code:Mapped[str]=mapped_column(String(40),nullable=False)
    title:Mapped[str]=mapped_column(String(180),nullable=False)
    provider:Mapped[str|None]=mapped_column(String(160))
    workload_hours:Mapped[Decimal|None]=mapped_column(Numeric(7,2))
    start_date:Mapped[date|None]=mapped_column(Date)
    end_date:Mapped[date|None]=mapped_column(Date)
    status:Mapped[str]=mapped_column(String(20),default="planejado",nullable=False)

class EmployeeTraining(TenantRecord, Base):
    __tablename__="employee_trainings"
    __table_args__=(UniqueConstraint("company_id","employee_id","training_id",name="uq_employee_training"),)
    employee_id:Mapped[int]=mapped_column(ForeignKey("employees.id",ondelete="CASCADE"))
    training_id:Mapped[int]=mapped_column(ForeignKey("trainings.id",ondelete="CASCADE"))
    status:Mapped[str]=mapped_column(String(20),default="inscrito",nullable=False)
    score:Mapped[Decimal|None]=mapped_column(Numeric(6,2))
    completed_at:Mapped[date|None]=mapped_column(Date)

# ATIVOS
class Asset(TenantRecord, Base):
    __tablename__="assets"
    __table_args__=(UniqueConstraint("company_id","asset_tag",name="uq_assets_tag"),CheckConstraint("acquisition_value>=0",name="ck_asset_value"))
    branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    warehouse_id:Mapped[int|None]=mapped_column(ForeignKey("warehouses.id",ondelete="SET NULL"))
    asset_tag:Mapped[str]=mapped_column(String(48),nullable=False)
    name:Mapped[str]=mapped_column(String(180),nullable=False)
    category:Mapped[str]=mapped_column(String(80),nullable=False)
    serial_number:Mapped[str|None]=mapped_column(String(100))
    acquisition_date:Mapped[date|None]=mapped_column(Date)
    acquisition_value:Mapped[Decimal]=mapped_column(Numeric(16,2),default=0,nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="ativo",nullable=False)

class MaintenanceOrder(TenantRecord, Base):
    __tablename__="maintenance_orders"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_maintenance_order_number"),CheckConstraint("cost>=0",name="ck_maintenance_order_cost"))
    asset_id:Mapped[int]=mapped_column(ForeignKey("assets.id",ondelete="RESTRICT"),index=True)
    responsible_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    maintenance_type:Mapped[str]=mapped_column(String(30),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="aberta",nullable=False)
    description:Mapped[str]=mapped_column(Text,nullable=False)
    scheduled_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    completed_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    cost:Mapped[Decimal]=mapped_column(Numeric(14,2),default=0,nullable=False)

class AssetMovement(TenantRecord, Base):
    __tablename__="asset_movements"
    asset_id:Mapped[int]=mapped_column(ForeignKey("assets.id",ondelete="RESTRICT"),index=True)
    from_branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    to_branch_id:Mapped[int|None]=mapped_column(ForeignKey("branches.id",ondelete="SET NULL"))
    moved_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    moved_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    reason:Mapped[str]=mapped_column(String(240),nullable=False)

# ADMINISTRAÇÃO E INTEGRAÇÕES
class Permission(TenantRecord, Base):
    __tablename__="permissions"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_permissions_code"),)
    code:Mapped[str]=mapped_column(String(100),nullable=False)
    name:Mapped[str]=mapped_column(String(140),nullable=False)
    description:Mapped[str|None]=mapped_column(String(255))

class RolePermission(TenantRecord, Base):
    __tablename__="role_permissions"
    __table_args__=(UniqueConstraint("company_id","role_id","permission_id",name="uq_role_permission"),)
    role_id:Mapped[int]=mapped_column(ForeignKey("roles.id",ondelete="CASCADE"))
    permission_id:Mapped[int]=mapped_column(ForeignKey("permissions.id",ondelete="CASCADE"))
    granted_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    granted_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)

class AccessRequest(TenantRecord, Base):
    __tablename__="access_requests"
    requester_id:Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
    target_user_id:Mapped[int]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"))
    permission_id:Mapped[int]=mapped_column(ForeignKey("permissions.id",ondelete="CASCADE"))
    status:Mapped[str]=mapped_column(String(20),default="pendente",nullable=False)
    justification:Mapped[str]=mapped_column(Text,nullable=False)
    decided_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    decided_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))

class Approval(TenantRecord, Base):
    __tablename__="approvals"
    __table_args__=(Index("ix_approvals_entity","company_id","entity_type","entity_id"),)
    entity_type:Mapped[str]=mapped_column(String(60),nullable=False)
    entity_id:Mapped[int]=mapped_column(Integer,nullable=False)
    requested_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    approver_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    status:Mapped[str]=mapped_column(String(20),default="pendente",nullable=False)
    requested_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    decided_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    comments:Mapped[str|None]=mapped_column(Text)

class IntegrationConnection(TenantRecord, Base):
    __tablename__="integration_connections"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_integration_connection_code"),)
    code:Mapped[str]=mapped_column(String(60),nullable=False)
    provider:Mapped[str]=mapped_column(String(80),nullable=False)
    name:Mapped[str]=mapped_column(String(140),nullable=False)
    status:Mapped[str]=mapped_column(String(20),default="inativa",nullable=False)
    configuration:Mapped[dict]=mapped_column(JSON,default=dict,nullable=False)
    secret_reference:Mapped[str|None]=mapped_column(String(255))

class IntegrationExecution(TenantRecord, Base):
    __tablename__="integration_executions"
    __table_args__=(CheckConstraint("records_processed>=0",name="ck_integration_execution_records"),)
    connection_id:Mapped[int]=mapped_column(ForeignKey("integration_connections.id",ondelete="CASCADE"),index=True)
    direction:Mapped[str]=mapped_column(String(12),nullable=False)
    status:Mapped[str]=mapped_column(String(20),nullable=False)
    started_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    finished_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    records_processed:Mapped[int]=mapped_column(Integer,default=0,nullable=False)
    error_message:Mapped[str|None]=mapped_column(Text)


# COMPLEMENTOS DE COMPRAS
class SupplierQuote(TenantRecord, Base):
    __tablename__="supplier_quotes"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_supplier_quotes_number"),CheckConstraint("total>=0",name="ck_supplier_quote_total"))
    request_id:Mapped[int|None]=mapped_column(ForeignKey("purchase_requests.id",ondelete="SET NULL"),index=True)
    supplier_id:Mapped[int]=mapped_column(ForeignKey("suppliers.id",ondelete="RESTRICT"),index=True)
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="recebida",nullable=False)
    valid_until:Mapped[date|None]=mapped_column(Date)
    delivery_days:Mapped[int|None]=mapped_column(Integer)
    total:Mapped[Decimal]=mapped_column(Numeric(16,2),default=0,nullable=False)
    payment_terms:Mapped[str|None]=mapped_column(String(160))
    notes:Mapped[str|None]=mapped_column(Text)

class SupplierQuoteItem(TenantRecord, Base):
    __tablename__="supplier_quote_items"
    quote_id:Mapped[int]=mapped_column(ForeignKey("supplier_quotes.id",ondelete="CASCADE"),index=True)
    product_id:Mapped[int|None]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    description:Mapped[str]=mapped_column(String(240),nullable=False)
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    unit_price:Mapped[Decimal]=mapped_column(Numeric(14,2),nullable=False)
    __table_args__=(CheckConstraint("quantity>0 AND unit_price>=0",name="ck_supplier_quote_item_values"),)

class PurchaseReturn(TenantRecord, Base):
    __tablename__="purchase_returns"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_purchase_returns_number"),)
    supplier_id:Mapped[int]=mapped_column(ForeignKey("suppliers.id",ondelete="RESTRICT"))
    receipt_id:Mapped[int|None]=mapped_column(ForeignKey("goods_receipts.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="aberta",nullable=False)
    returned_at:Mapped[date]=mapped_column(Date,nullable=False)
    reason:Mapped[str]=mapped_column(String(240),nullable=False)

class PurchaseReturnItem(TenantRecord, Base):
    __tablename__="purchase_return_items"
    return_id:Mapped[int]=mapped_column(ForeignKey("purchase_returns.id",ondelete="CASCADE"),index=True)
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    unit_cost:Mapped[Decimal]=mapped_column(Numeric(14,2),nullable=False)
    __table_args__=(CheckConstraint("quantity>0 AND unit_cost>=0",name="ck_purchase_return_item_values"),)

# COMPLEMENTOS DE VENDAS
class SalesQuote(TenantRecord, Base):
    __tablename__="sales_quotes"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_sales_quotes_number"),CheckConstraint("total>=0",name="ck_sales_quote_total"))
    customer_id:Mapped[int]=mapped_column(ForeignKey("customers.id",ondelete="RESTRICT"),index=True)
    opportunity_id:Mapped[int|None]=mapped_column(ForeignKey("sales_opportunities.id",ondelete="SET NULL"))
    seller_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="rascunho",nullable=False)
    issued_at:Mapped[date]=mapped_column(Date,nullable=False)
    valid_until:Mapped[date|None]=mapped_column(Date)
    total:Mapped[Decimal]=mapped_column(Numeric(16,2),default=0,nullable=False)
    notes:Mapped[str|None]=mapped_column(Text)

class SalesQuoteItem(TenantRecord, Base):
    __tablename__="sales_quote_items"
    quote_id:Mapped[int]=mapped_column(ForeignKey("sales_quotes.id",ondelete="CASCADE"),index=True)
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    description:Mapped[str]=mapped_column(String(240),nullable=False)
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    unit_price:Mapped[Decimal]=mapped_column(Numeric(14,2),nullable=False)
    discount:Mapped[Decimal]=mapped_column(Numeric(14,2),default=0,nullable=False)
    __table_args__=(CheckConstraint("quantity>0 AND unit_price>=0 AND discount>=0",name="ck_sales_quote_item_values"),)

class SalesReturn(TenantRecord, Base):
    __tablename__="sales_returns"
    __table_args__=(UniqueConstraint("company_id","number",name="uq_sales_returns_number"),)
    sales_order_id:Mapped[int]=mapped_column(ForeignKey("sales_orders.id",ondelete="RESTRICT"),index=True)
    customer_id:Mapped[int]=mapped_column(ForeignKey("customers.id",ondelete="RESTRICT"))
    number:Mapped[str]=mapped_column(String(40),nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="solicitada",nullable=False)
    returned_at:Mapped[date]=mapped_column(Date,nullable=False)
    reason:Mapped[str]=mapped_column(String(240),nullable=False)

class SalesReturnItem(TenantRecord, Base):
    __tablename__="sales_return_items"
    return_id:Mapped[int]=mapped_column(ForeignKey("sales_returns.id",ondelete="CASCADE"),index=True)
    sales_order_item_id:Mapped[int]=mapped_column(ForeignKey("sales_order_items.id",ondelete="RESTRICT"))
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    unit_price:Mapped[Decimal]=mapped_column(Numeric(14,2),nullable=False)
    __table_args__=(CheckConstraint("quantity>0 AND unit_price>=0",name="ck_sales_return_item_values"),)

# ROTAS E COMPROVANTES DE ENTREGA
class DeliveryRoute(TenantRecord, Base):
    __tablename__="delivery_routes"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_delivery_routes_code"),)
    vehicle_id:Mapped[int|None]=mapped_column(ForeignKey("fleet_vehicles.id",ondelete="SET NULL"))
    driver_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL"))
    code:Mapped[str]=mapped_column(String(40),nullable=False)
    name:Mapped[str]=mapped_column(String(160),nullable=False)
    route_date:Mapped[date]=mapped_column(Date,nullable=False)
    status:Mapped[str]=mapped_column(String(24),default="planejada",nullable=False)
    start_location:Mapped[str|None]=mapped_column(String(240))
    end_location:Mapped[str|None]=mapped_column(String(240))

class DeliveryProof(TenantRecord, Base):
    __tablename__="delivery_proofs"
    delivery_id:Mapped[int]=mapped_column(ForeignKey("deliveries.id",ondelete="CASCADE"),index=True)
    received_by:Mapped[str]=mapped_column(String(160),nullable=False)
    document_reference:Mapped[str|None]=mapped_column(String(100))
    signed_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    latitude:Mapped[Decimal|None]=mapped_column(Numeric(10,7))
    longitude:Mapped[Decimal|None]=mapped_column(Numeric(10,7))
    notes:Mapped[str|None]=mapped_column(Text)

# APLICAÇÕES AGRÍCOLAS
class InputApplication(TenantRecord, Base):
    __tablename__="input_applications"
    season_id:Mapped[int]=mapped_column(ForeignKey("crop_seasons.id",ondelete="CASCADE"),index=True)
    field_activity_id:Mapped[int|None]=mapped_column(ForeignKey("field_activities.id",ondelete="SET NULL"))
    product_id:Mapped[int]=mapped_column(ForeignKey("products.id",ondelete="RESTRICT"))
    applied_at:Mapped[date]=mapped_column(Date,nullable=False)
    quantity:Mapped[Decimal]=mapped_column(Numeric(14,3),nullable=False)
    unit:Mapped[str]=mapped_column(String(12),nullable=False)
    application_method:Mapped[str|None]=mapped_column(String(100))
    responsible_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL"))
    __table_args__=(CheckConstraint("quantity>0",name="ck_input_application_quantity"),)

# ROTEIRO E EXECUÇÃO INDUSTRIAL
class ProductionOperation(TenantRecord, Base):
    __tablename__="production_operations"
    order_id:Mapped[int]=mapped_column(ForeignKey("production_orders.id",ondelete="CASCADE"),index=True)
    sequence_number:Mapped[int]=mapped_column(Integer,nullable=False)
    operation_name:Mapped[str]=mapped_column(String(140),nullable=False)
    work_center:Mapped[str|None]=mapped_column(String(100))
    status:Mapped[str]=mapped_column(String(24),default="pendente",nullable=False)
    planned_minutes:Mapped[int|None]=mapped_column(Integer)
    actual_minutes:Mapped[int|None]=mapped_column(Integer)
    started_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    finished_at:Mapped[datetime|None]=mapped_column(DateTime(timezone=True))
    __table_args__=(UniqueConstraint("company_id","order_id","sequence_number",name="uq_production_operation_sequence"),)

# DESENVOLVIMENTO E AVALIAÇÃO DE PESSOAS
class PerformanceReview(TenantRecord, Base):
    __tablename__="performance_reviews"
    employee_id:Mapped[int]=mapped_column(ForeignKey("employees.id",ondelete="CASCADE"),index=True)
    reviewer_id:Mapped[int|None]=mapped_column(ForeignKey("employees.id",ondelete="SET NULL"))
    period_start:Mapped[date]=mapped_column(Date,nullable=False)
    period_end:Mapped[date]=mapped_column(Date,nullable=False)
    score:Mapped[Decimal|None]=mapped_column(Numeric(6,2))
    status:Mapped[str]=mapped_column(String(20),default="rascunho",nullable=False)
    strengths:Mapped[str|None]=mapped_column(Text)
    development_goals:Mapped[str|None]=mapped_column(Text)

# PLANEJAMENTO DE MANUTENÇÃO E CICLO DE VIDA DOS ATIVOS
class MaintenancePlan(TenantRecord, Base):
    __tablename__="maintenance_plans"
    __table_args__=(UniqueConstraint("company_id","code",name="uq_maintenance_plans_code"),)
    asset_id:Mapped[int]=mapped_column(ForeignKey("assets.id",ondelete="CASCADE"),index=True)
    code:Mapped[str]=mapped_column(String(40),nullable=False)
    description:Mapped[str]=mapped_column(String(240),nullable=False)
    frequency_days:Mapped[int]=mapped_column(Integer,nullable=False)
    last_performed_at:Mapped[date|None]=mapped_column(Date)
    next_due_at:Mapped[date|None]=mapped_column(Date)
    active:Mapped[bool]=mapped_column(Boolean,default=True,nullable=False)

ENTERPRISE_TABLES = [
    PurchaseRequest.__table__, PurchaseRequestItem.__table__, PurchaseOrder.__table__,
    PurchaseOrderItem.__table__, GoodsReceipt.__table__, GoodsReceiptItem.__table__,
    SalesOpportunity.__table__, SalesOrder.__table__, SalesOrderItem.__table__, SalesInvoice.__table__,
    FleetVehicle.__table__, Delivery.__table__, DeliveryItem.__table__, DeliveryOccurrence.__table__,
    FarmProperty.__table__, FarmPlot.__table__, CropSeason.__table__, FieldActivity.__table__, Harvest.__table__,
    ProductionOrder.__table__, ProductionMaterial.__table__, QualityInspection.__table__,
    Department.__table__, Employee.__table__, EmployeeContract.__table__, Training.__table__, EmployeeTraining.__table__,
    Asset.__table__, MaintenanceOrder.__table__, AssetMovement.__table__,
    Permission.__table__, RolePermission.__table__, AccessRequest.__table__, Approval.__table__,
    IntegrationConnection.__table__, IntegrationExecution.__table__,
    SupplierQuote.__table__, SupplierQuoteItem.__table__, PurchaseReturn.__table__, PurchaseReturnItem.__table__,
    SalesQuote.__table__, SalesQuoteItem.__table__, SalesReturn.__table__, SalesReturnItem.__table__,
    DeliveryRoute.__table__, DeliveryProof.__table__, InputApplication.__table__, ProductionOperation.__table__,
    PerformanceReview.__table__, MaintenancePlan.__table__,
]
