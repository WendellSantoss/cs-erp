from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.session import get_db

router = APIRouter(tags=["Saúde"])


@router.get("/health", summary="Verificar disponibilidade da API")
def health_check() -> dict[str, str]:
    """Verifica se o processo da API está ativo (liveness)."""
    return {"status": "ok", "service": "cs-erp-api"}


@router.get("/ready", summary="Verificar prontidão da API")
def readiness_check(db: Session = Depends(get_db)) -> dict[str, str]:
    """Verifica se a API consegue atender requisições que dependem do banco."""
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={
                "status": "indisponivel",
                "service": "cs-erp-api",
                "dependency": "banco_de_dados",
            },
        ) from exc
    return {"status": "ok", "service": "cs-erp-api", "database": "ok"}
