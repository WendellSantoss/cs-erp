from app.modules.platform.models import Company


def test_company_model_uses_company_table():
    assert Company.__tablename__ == "companies"
    assert "name" in Company.__table__.columns
    assert "slug" in Company.__table__.columns
    assert "active" in Company.__table__.columns
