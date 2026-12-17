from app.modules.business.models import Customer, Product, StockMovement, Supplier, Warehouse

def test_business_models_are_registered():
    assert Customer.__tablename__ == "customers"
    assert Supplier.__tablename__ == "suppliers"
    assert Product.__tablename__ == "products"
    assert Warehouse.__tablename__ == "warehouses"
    assert StockMovement.__tablename__ == "stock_movements"
