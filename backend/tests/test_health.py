from fastapi.testclient import TestClient

from app.db.session import get_db
from app.main import app

client = TestClient(app)


def test_health_endpoint_returns_ok():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "cs-erp-api"}


def test_readiness_endpoint_checks_database():
    class FakeDatabase:
        def execute(self, statement):
            assert str(statement) == "SELECT 1"

    def override_get_db():
        yield FakeDatabase()

    app.dependency_overrides[get_db] = override_get_db
    try:
        response = client.get("/api/v1/ready")
    finally:
        app.dependency_overrides.pop(get_db, None)

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "cs-erp-api",
        "database": "ok",
    }


def test_readiness_endpoint_reports_database_failure():
    from sqlalchemy.exc import OperationalError

    class UnavailableDatabase:
        def execute(self, statement):
            raise OperationalError("SELECT 1", {}, Exception("database unavailable"))

    def override_get_db():
        yield UnavailableDatabase()

    app.dependency_overrides[get_db] = override_get_db
    try:
        response = client.get("/api/v1/ready")
    finally:
        app.dependency_overrides.pop(get_db, None)

    assert response.status_code == 503
    assert response.json()["detail"]["dependency"] == "banco_de_dados"


def test_root_endpoint_identifies_application():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "CS-ERP"
