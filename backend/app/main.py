from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.health import router as health_router
from app.api.routes.auth import router as auth_router
from app.api.routes.platform import router as platform_router
from app.api.routes.business import router as business_router
from app.api.routes.workspace import router as workspace_router
from app.api.routes.finance import router as finance_router
from app.api.routes.workflows import router as workflows_router
from app.api.routes.purchases import router as purchases_router
from app.core.config import settings

app = FastAPI(title=settings.app_name, version="0.3.0",
              description="Plataforma empresarial modular do CS-ERP.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)
app.include_router(health_router, prefix=settings.api_prefix)
app.include_router(auth_router, prefix=settings.api_prefix)
app.include_router(platform_router, prefix=settings.api_prefix)
app.include_router(business_router, prefix=settings.api_prefix)
app.include_router(workspace_router, prefix=settings.api_prefix)
app.include_router(finance_router, prefix=settings.api_prefix)
app.include_router(workflows_router, prefix=settings.api_prefix)
app.include_router(purchases_router, prefix=settings.api_prefix)

@app.get("/", include_in_schema=False)
def root() -> dict[str, str]:
    return {"name": settings.app_name, "docs": "/docs"}
