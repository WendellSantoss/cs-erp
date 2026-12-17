from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint_returns_ok():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "cs-erp-api"}


def test_root_endpoint_identifies_application():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "CS-ERP"
