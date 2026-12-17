from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.dependencies import get_current_user
from app.core.security import create_access_token, verify_password
from app.db.session import get_db
from app.modules.platform.models import User
from app.modules.platform.schemas import CurrentUser, LoginRequest, TokenResponse
from app.modules.platform.service import record_audit

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, request: Request, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == str(payload.email).lower()).first()
    if user is None or not user.active or not user.company.active or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    token = create_access_token(user_id=user.id, company_id=user.company_id)
    record_audit(db, company_id=user.company_id, user_id=user.id, action="login",
                 resource="sessao", ip_address=request.client.host if request.client else None)
    db.commit()
    return TokenResponse(access_token=token, expires_in=settings.access_token_minutes * 60)

@router.get("/me", response_model=CurrentUser)
def me(user: User = Depends(get_current_user)):
    return CurrentUser(id=user.id, company_id=user.company_id, branch_id=user.branch_id,
                       name=user.name, email=user.email, roles=[role.name for role in user.roles],
                       is_superuser=user.is_superuser)

@router.post("/logout", status_code=204)
def logout(user: User = Depends(get_current_user)):
    # Tokens are stateless; the client must discard the token. Revocation requires a denylist.
    return None
