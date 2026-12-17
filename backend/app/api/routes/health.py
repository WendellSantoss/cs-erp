from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.session import get_db

router = APIRouter(tags=["Health"])


@router.get("/health", summary="Check API availability")
def health_check() -> dict[str, str]:
    """Check whether the API process is active (liveness)."""
    return {"status": "ok", "service": "cs-erp-api"}


@router.get("/ready", summary="Check API readiness")
def readiness_check(db: Session = Depends(get_db)) -> dict[str, str]:
    """Check whether the API can serve requests that depend on the database."""
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={
                "status": "unavailable",
                "service": "cs-erp-api",
                "dependency": "database",
            },
        ) from exc
    return {"status": "ok", "service": "cs-erp-api", "database": "ok"}
