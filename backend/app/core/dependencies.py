from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.modules.platform.models import User
from app.core.security import decode_access_token

_bearer = HTTPBearer(auto_error=False)

def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
                     db: Session = Depends(get_db)) -> User:
    error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required.",
                          headers={"WWW-Authenticate": "Bearer"})
    if credentials is None:
        raise error
    try:
        payload = decode_access_token(credentials.credentials)
        user_id = int(payload["sub"])
        company_id = int(payload["company_id"])
    except Exception:
        raise error
    user = db.query(User).filter(User.id == user_id, User.company_id == company_id,
                                 User.active.is_(True)).first()
    if user is None or not user.company.active:
        raise error
    return user

def require_roles(*allowed: str):
    def dependency(user: User = Depends(get_current_user)) -> User:
        names = {role.name for role in user.roles}
        if not user.is_superuser and not names.intersection(allowed):
            raise HTTPException(status_code=403, detail="Insufficient permission.")
        return user
    return dependency
