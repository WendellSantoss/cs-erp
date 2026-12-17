from datetime import date, datetime
from decimal import Decimal
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.db.session import get_db
from app.modules.operations.models import ERPDocument, ERPRecord
from app.modules.platform.models import User
from app.modules.platform.service import record_audit

router = APIRouter(prefix="/workflows", tags=["Fluxos operacionais"])

# Operações suportadas pelo núcleo de workflows. Registros representam cadastros
# operacionais; documentos representam artefatos com numeração, parceiro e valor.
WORKFLOWS: dict[str, dict[str, tuple[str, str, tuple[str, ...]]]] = {
    "compras": {
        "requisicoes": ("record", "requisicoes", ("administrador", "compras")),
        "cotacoes": ("document", "cotacao", ("administrador", "compras")),
        "pedidos": ("document", "pedido_compra", ("administrador", "compras")),
        "recebimentos": ("document", "recebimento", ("administrador", "compras", "estoque")),
    },
    "vendas": {
        "orcamentos": ("document", "orcamento_venda", ("administrador", "comercial")),
        "pedidos": ("document", "pedido_venda", ("administrador", "comercial")),
        "faturamentos": ("document", "faturamento", ("administrador", "comercial", "financeiro")),
        "devolucoes": ("document", "devolucao_venda", ("administrador", "comercial", "estoque")),
    },
    "estoque": {
        "inventarios": ("record", "inventarios", ("administrador", "estoque")),
        "transferencias": ("record", "transferencias", ("administrador", "estoque")),
        "reservas": ("record", "reservas", ("administrador", "estoque", "comercial")),
        "rastreabilidade": ("record", "rastreabilidade", ("administrador", "estoque")),
    },
    "logistica": {
        "rotas": ("record", "rotas", ("administrador", "logistica")),
        "entregas": ("record", "entregas", ("administrador", "logistica")),
        "veiculos": ("record", "veiculos", ("administrador", "logistica")),
        "acompanhamentos": ("record", "acompanhamentos", ("administrador", "logistica")),
    },
    "agricultura": {
        "propriedades": ("record", "propriedades", ("administrador", "agricultura")),
        "safras": ("record", "safras", ("administrador", "agricultura")),
        "talhoes": ("record", "talhoes", ("administrador", "agricultura")),
        "atividades_campo": ("record", "atividades_campo", ("administrador", "agricultura")),
    },
    "industria": {
        "ordens_producao": ("document", "ordem_producao", ("administrador", "industria")),
        "materiais": ("record", "materiais", ("administrador", "industria", "estoque")),
        "inspecoes_qualidade": ("record", "inspecoes_qualidade", ("administrador", "industria")),
    },
    "pessoas": {
        "funcionarios": ("record", "funcionarios", ("administrador", "rh")),
        "equipes": ("record", "equipes", ("administrador", "rh")),
        "departamentos": ("record", "departamentos", ("administrador", "rh")),
    },
    "administracao": {
        "permissoes": ("record", "permissoes", ("administrador",)),
        "configuracoes": ("record", "configuracoes", ("administrador",)),
    },
}

class WorkflowCreate(BaseModel):
    codigo: str = Field(min_length=1, max_length=48)
    titulo: str = Field(min_length=2, max_length=180)
    descricao: str | None = Field(default=None, max_length=4000)
    parceiro: str | None = Field(default=None, max_length=180)
    valor: Decimal = Field(default=Decimal("0"), ge=0, max_digits=16, decimal_places=2)
    data_emissao: date | None = None
    data_vencimento: date | None = None
    dados: dict[str, Any] = Field(default_factory=dict)

class WorkflowResult(BaseModel):
    recurso: str
    id: int
    modulo: str
    operacao: str
    codigo: str
    titulo: str
    situacao: str
    valor: Decimal
    criado_em: datetime
    dados: dict[str, Any]

def _definition(module: str, operation: str):
    operations = WORKFLOWS.get(module)
    if operations is None or operation not in operations:
        raise HTTPException(status_code=404, detail="Fluxo operacional não encontrado")
    return operations[operation]

def _authorize(user: User, allowed: tuple[str, ...]):
    roles = {role.name for role in user.roles}
    if not user.is_superuser and not roles.intersection(allowed):
        raise HTTPException(status_code=403, detail="Você não possui permissão para este fluxo")

def _result(resource: str, item: ERPRecord | ERPDocument, module: str, operation: str):
    if resource == "document":
        return {
            "recurso": resource, "id": item.id, "modulo": module, "operacao": operation,
            "codigo": item.number, "titulo": item.title, "situacao": item.status,
            "valor": item.total, "criado_em": item.created_at, "dados": item.data,
        }
    return {
        "recurso": resource, "id": item.id, "modulo": module, "operacao": operation,
        "codigo": item.code, "titulo": item.name, "situacao": item.status,
        "valor": Decimal("0"), "criado_em": item.created_at, "dados": item.data,
    }

@router.post("/{module}/{operation}", response_model=WorkflowResult, status_code=201)
def create_workflow(module: str, operation: str, payload: WorkflowCreate, request: Request,
                    user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    resource, kind, allowed_roles = _definition(module, operation)
    _authorize(user, allowed_roles)
    if payload.data_vencimento and payload.data_emissao and payload.data_vencimento < payload.data_emissao:
        raise HTTPException(status_code=422, detail="A data final não pode anteceder a data inicial")

    if resource == "document":
        duplicate = db.query(ERPDocument.id).filter_by(
            company_id=user.company_id, module=module, kind=kind, number=payload.codigo
        ).first()
        if duplicate:
            raise HTTPException(status_code=409, detail="Já existe um documento com este código")
        item = ERPDocument(
            company_id=user.company_id, created_by=user.id, module=module, kind=kind,
            number=payload.codigo, title=payload.titulo, partner_name=payload.parceiro,
            issue_date=payload.data_emissao, due_date=payload.data_vencimento,
            total=payload.valor, status="rascunho",
            data={"descricao": payload.descricao, **payload.dados},
        )
    else:
        duplicate = db.query(ERPRecord.id).filter_by(
            company_id=user.company_id, module=module, entity=kind, code=payload.codigo
        ).first()
        if duplicate:
            raise HTTPException(status_code=409, detail="Já existe um registro com este código")
        item = ERPRecord(
            company_id=user.company_id, created_by=user.id, module=module, entity=kind,
            code=payload.codigo, name=payload.titulo, description=payload.descricao,
            status="ativo", data={"parceiro": payload.parceiro, "valor": str(payload.valor), **payload.dados},
        )

    db.add(item)
    db.flush()
    record_audit(
        db, company_id=user.company_id, user_id=user.id, action="criar_fluxo",
        resource=f"{module}.{operation}", resource_id=str(item.id),
        details={"codigo": payload.codigo, "tipo_recurso": resource},
        ip_address=request.client.host if request.client else None,
    )
    db.commit()
    db.refresh(item)
    return _result(resource, item, module, operation)

@router.get("/{module}/{operation}", response_model=list[WorkflowResult])
def list_workflows(module: str, operation: str,
                   limit: int = Query(default=100, ge=1, le=500),
                   offset: int = Query(default=0, ge=0),
                   user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    resource, kind, allowed_roles = _definition(module, operation)
    _authorize(user, allowed_roles)
    if resource == "document":
        items = db.query(ERPDocument).filter_by(
            company_id=user.company_id, module=module, kind=kind
        ).order_by(ERPDocument.created_at.desc(), ERPDocument.id.desc()).offset(offset).limit(limit).all()
    else:
        items = db.query(ERPRecord).filter_by(
            company_id=user.company_id, module=module, entity=kind
        ).order_by(ERPRecord.created_at.desc(), ERPRecord.id.desc()).offset(offset).limit(limit).all()
    return [_result(resource, item, module, operation) for item in items]

@router.get("/indicadores/resumo")
def workflow_summary(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    records = db.query(ERPRecord.module, func.count(ERPRecord.id)).filter_by(
        company_id=user.company_id
    ).group_by(ERPRecord.module).all()
    documents = db.query(
        ERPDocument.module, ERPDocument.status, func.count(ERPDocument.id),
        func.coalesce(func.sum(ERPDocument.total), 0),
    ).filter_by(company_id=user.company_id).group_by(
        ERPDocument.module, ERPDocument.status
    ).all()
    overdue = db.query(func.count(ERPDocument.id)).filter(
        ERPDocument.company_id == user.company_id,
        ERPDocument.due_date < date.today(),
        ERPDocument.status.notin_([ "pago", "recebido", "cancelado", "concluido" ]),
    ).scalar() or 0
    return {
        "registros_por_modulo": {module: count for module, count in records},
        "documentos_por_modulo_situacao": [
            {"modulo": module, "situacao": status, "quantidade": count, "valor": str(total)}
            for module, status, count, total in documents
        ],
        "documentos_vencidos": overdue,
    }
