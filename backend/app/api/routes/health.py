from fastapi import APIRouter

router = APIRouter(tags=["Saúde"])


@router.get("/health", summary="Verificar disponibilidade da API")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "cs-erp-api"}
