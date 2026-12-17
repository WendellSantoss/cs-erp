from app.core.security import create_access_token, decode_access_token, hash_password, verify_password

def test_password_hash_is_not_plain_text_and_verifies():
    hashed = hash_password("Senha-segura-123!")
    assert hashed != "Senha-segura-123!"
    assert verify_password("Senha-segura-123!", hashed)
    assert not verify_password("Senha-incorreta-123!", hashed)

def test_access_token_contains_user_and_company_scope():
    token = create_access_token(user_id=7, company_id=3)
    payload = decode_access_token(token)
    assert payload["sub"] == "7"
    assert payload["company_id"] == 3
