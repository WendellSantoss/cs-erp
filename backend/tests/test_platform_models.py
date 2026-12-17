from app.modules.platform.models import AuditLog, Branch, Company, Role, User

def test_platform_models_are_registered():
    assert Company.__tablename__ == "companies"
    assert Branch.__tablename__ == "branches"
    assert User.__tablename__ == "users"
    assert Role.__tablename__ == "roles"
    assert AuditLog.__tablename__ == "audit_logs"
