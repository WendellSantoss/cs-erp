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
from app.modules.business.models import Product, StockMovement, Warehouse
from app.modules.platform.models import AuditLog, User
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
        "devolucoes": ("document", "devolucao_compra", ("administrador", "compras", "estoque")),
        "fornecedores": ("record", "fornecedores", ("administrador", "compras")),
        "condicoes_pagamento": ("record", "condicoes_pagamento", ("administrador", "compras")),
    },
    "vendas": {
        "orcamentos": ("document", "orcamento_venda", ("administrador", "comercial")),
        "pedidos": ("document", "pedido_venda", ("administrador", "comercial")),
        "faturamentos": ("document", "faturamento", ("administrador", "comercial", "financeiro")),
        "devolucoes": ("document", "devolucao_venda", ("administrador", "comercial", "estoque")),
        "clientes": ("record", "clientes", ("administrador", "comercial")),
        "tabelas_preco": ("record", "tabelas_preco", ("administrador", "comercial")),
        "vendedores": ("record", "vendedores", ("administrador", "comercial")),
        "canais_venda": ("record", "canais_venda", ("administrador", "comercial")),
    },
    "estoque": {
        "inventarios": ("record", "inventarios", ("administrador", "estoque")),
        "transferencias": ("record", "transferencias", ("administrador", "estoque")),
        "reservas": ("record", "reservas", ("administrador", "estoque", "comercial")),
        "rastreabilidade": ("record", "rastreabilidade", ("administrador", "estoque")),
        "categorias": ("record", "categorias", ("administrador", "estoque")),
        "unidades": ("record", "unidades", ("administrador", "estoque")),
    },
    "logistica": {
        "rotas": ("record", "rotas", ("administrador", "logistica")),
        "entregas": ("record", "entregas", ("administrador", "logistica")),
        "veiculos": ("record", "veiculos", ("administrador", "logistica")),
        "acompanhamentos": ("record", "acompanhamentos", ("administrador", "logistica")),
    },
    "logistica": {
        "rotas": ("record", "rotas", ("administrador", "logistica")),
        "entregas": ("record", "entregas", ("administrador", "logistica")),
        "veiculos": ("record", "veiculos", ("administrador", "logistica")),
        "acompanhamentos": ("record", "acompanhamentos", ("administrador", "logistica")),
        "ordem_entrega": ("document", "ordem_entrega", ("administrador", "logistica")),
        "ocorrencia_entrega": ("document", "ocorrencia_entrega", ("administrador", "logistica")),
        "comprovante_entrega": ("document", "comprovante_entrega", ("administrador", "logistica")),
    },
    "agricultura": {
        "propriedades": ("record", "propriedades", ("administrador", "agricultura")),
        "safras": ("record", "safras", ("administrador", "agricultura")),
        "talhoes": ("record", "talhoes", ("administrador", "agricultura")),
        "atividades_campo": ("record", "atividades_campo", ("administrador", "agricultura")),
        "culturas": ("record", "culturas", ("administrador", "agricultura")),
        "insumos": ("record", "insumos", ("administrador", "agricultura")),
        "maquinas": ("record", "maquinas", ("administrador", "agricultura")),
        "planejamento_safra": ("document", "planejamento_safra", ("administrador", "agricultura")),
        "aplicacao_insumo": ("document", "aplicacao_insumo", ("administrador", "agricultura")),
        "colheita": ("document", "colheita", ("administrador", "agricultura")),
        "atividade_campo": ("document", "atividade_campo", ("administrador", "agricultura")),
    },
    "industria": {
        "ordens_producao": ("document", "ordem_producao", ("administrador", "industria")),
        "materiais": ("record", "materiais", ("administrador", "industria", "estoque")),
        "inspecoes_qualidade": ("record", "inspecoes_qualidade", ("administrador", "industria")),
        "produtos_acabados": ("record", "produtos_acabados", ("administrador", "industria")),
        "materias_primas": ("record", "materias_primas", ("administrador", "industria")),
        "estruturas_produto": ("record", "estruturas_produto", ("administrador", "industria")),
        "centros_trabalho": ("record", "centros_trabalho", ("administrador", "industria")),
        "roteiros": ("record", "roteiros", ("administrador", "industria")),
        "apontamento_producao": ("document", "apontamento_producao", ("administrador", "industria")),
        "consumo_material": ("document", "consumo_material", ("administrador", "industria", "estoque")),
        "controle_qualidade": ("document", "controle_qualidade", ("administrador", "industria")),
    },
    "pessoas": {
        "funcionarios": ("record", "funcionarios", ("administrador", "rh")),
        "equipes": ("record", "equipes", ("administrador", "rh")),
        "departamentos": ("record", "departamentos", ("administrador", "rh")),
        "cargos": ("record", "cargos", ("administrador", "rh")),
        "habilidades": ("record", "habilidades", ("administrador", "rh")),
        "admissao": ("document", "admissao", ("administrador", "rh")),
        "movimentacao_funcional": ("document", "movimentacao_funcional", ("administrador", "rh")),
        "avaliacao": ("document", "avaliacao", ("administrador", "rh")),
        "treinamento": ("document", "treinamento", ("administrador", "rh")),
    },
    "ativos": {
        "ativos": ("record", "ativos", ("administrador", "estoque")),
        "equipamentos": ("record", "equipamentos", ("administrador", "estoque")),
        "veiculos": ("record", "veiculos", ("administrador", "logistica")),
        "planos_manutencao": ("record", "planos_manutencao", ("administrador", "estoque")),
        "locais": ("record", "locais", ("administrador", "estoque")),
        "ordens_manutencao": ("document", "ordem_manutencao", ("administrador", "estoque")),
        "inspecao": ("document", "inspecao", ("administrador", "estoque")),
        "movimentacao_ativo": ("document", "movimentacao_ativo", ("administrador", "estoque")),
        "baixa_patrimonial": ("document", "baixa_patrimonial", ("administrador", "estoque")),
    },
    "operacoes": {
        "ordens_servico": ("record", "ordens_servico", ("administrador", "operador")),
        "tarefas": ("record", "tarefas", ("administrador", "operador")),
        "equipes": ("record", "equipes", ("administrador", "operador")),
        "locais": ("record", "locais", ("administrador", "operador")),
        "contratos": ("record", "contratos", ("administrador", "operador")),
        "ordem_servico": ("document", "ordem_servico", ("administrador", "operador")),
        "apontamento": ("document", "apontamento", ("administrador", "operador")),
        "checklist": ("document", "checklist", ("administrador", "operador")),
        "ocorrencia": ("document", "ocorrencia", ("administrador", "operador")),
    },
    "administracao": {
        "permissoes": ("record", "permissoes", ("administrador",)),
        "configuracoes": ("record", "configuracoes", ("administrador",)),
        "politicas": ("record", "politicas", ("administrador",)),
        "integracoes": ("record", "integracoes", ("administrador",)),
        "perfis_acesso": ("record", "perfis_acesso", ("administrador",)),
        "parametros": ("record", "parametros", ("administrador",)),
        "solicitacao_acesso": ("document", "solicitacao_acesso", ("administrador",)),
        "execucao_integracao": ("document", "execucao_integracao", ("administrador",)),
        "evento_conformidade": ("document", "evento_conformidade", ("administrador",)),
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

class WorkflowStatus(BaseModel):
    situacao: str = Field(min_length=2, max_length=24)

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

        operational_data = {"parceiro": payload.parceiro, "valor": str(payload.valor), **payload.dados}
        if module == "estoque" and operation in {"transferencias", "reservas"}:
            try:
                product_id = int(payload.dados["produto_id"])
                source_id = int(payload.dados["deposito_origem_id"] if operation == "transferencias" else payload.dados["deposito_id"])
                quantity = Decimal(str(payload.dados["quantidade"]))
                target_id = int(payload.dados["deposito_destino_id"]) if operation == "transferencias" else None
            except (KeyError, TypeError, ValueError, ArithmeticError):
                raise HTTPException(status_code=422, detail="Informe produto_id, depósito(s) e quantidade nos dados do fluxo")
            if not quantity.is_finite() or quantity <= 0:
                raise HTTPException(status_code=422, detail="A quantidade deve ser maior que zero")
            product = db.query(Product).filter_by(id=product_id, company_id=user.company_id, active=True).first()
            source = db.query(Warehouse).filter_by(id=source_id, company_id=user.company_id, active=True).first()
            if product is None or source is None:
                raise HTTPException(status_code=404, detail="Produto ou depósito de origem não encontrado nesta empresa")
            movements = db.query(StockMovement).filter_by(
                company_id=user.company_id, product_id=product_id, warehouse_id=source_id
            ).all()
            balance = sum((m.quantity if m.kind in ("entrada", "ajuste") else -m.quantity for m in movements), Decimal("0"))
            reserved_rows = db.query(ERPRecord).filter_by(
                company_id=user.company_id, module="estoque", entity="reservas", status="ativo"
            ).all()
            reserved = sum((Decimal(str(row.data.get("quantidade", "0")))
                            for row in reserved_rows
                            if int(row.data.get("produto_id", -1)) == product_id
                            and int(row.data.get("deposito_id", -1)) == source_id), Decimal("0"))
            if quantity > balance - reserved:
                raise HTTPException(status_code=409, detail="Saldo disponível insuficiente após considerar reservas")
            if operation == "transferencias":
                target = db.query(Warehouse).filter_by(id=target_id, company_id=user.company_id, active=True).first()
                if target is None or target.id == source.id:
                    raise HTTPException(status_code=422, detail="Depósito de destino inválido")
                db.add_all([
                    StockMovement(company_id=user.company_id, user_id=user.id, product_id=product_id,
                                  warehouse_id=source_id, kind="saida", quantity=quantity,
                                  reference=payload.codigo, notes=f"Transferência para {target.code}"),
                    StockMovement(company_id=user.company_id, user_id=user.id, product_id=product_id,
                                  warehouse_id=target.id, kind="entrada", quantity=quantity,
                                  reference=payload.codigo, notes=f"Transferência de {source.code}"),
                ])
                operational_data.update({"produto_id": product_id, "deposito_origem_id": source_id,
                                         "deposito_destino_id": target.id, "quantidade": str(quantity)})
            else:
                operational_data.update({"produto_id": product_id, "deposito_id": source_id,
                                         "quantidade": str(quantity)})
        item = ERPRecord(
            company_id=user.company_id, created_by=user.id, module=module, entity=kind,
            code=payload.codigo, name=payload.titulo, description=payload.descricao,
            status="ativo", data=operational_data,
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

@router.get("/auditoria")
def list_audit_events(action: str | None = None, resource: str | None = None,
                      limit: int = Query(default=100, ge=1, le=500),
                      offset: int = Query(default=0, ge=0),
                      user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    _authorize(user, ("administrador",))
    query = db.query(AuditLog).filter(AuditLog.company_id == user.company_id)
    if action:
        query = query.filter(AuditLog.action == action)
    if resource:
        query = query.filter(AuditLog.resource == resource)
    events = query.order_by(AuditLog.created_at.desc(), AuditLog.id.desc()).offset(offset).limit(limit).all()
    return [{
        "id": event.id, "usuario_id": event.user_id, "acao": event.action,
        "recurso": event.resource, "recurso_id": event.resource_id,
        "detalhes": event.details, "ip": event.ip_address, "criado_em": event.created_at,
    } for event in events]

@router.get("/relatorio-csv/{module}")
def export_domain_csv(module: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if module not in {"compras", "vendas", "estoque", "logistica", "agricultura", "industria", "pessoas", "administracao", "financeiro", "ativos", "operacoes"}:
        raise HTTPException(status_code=404, detail="Módulo não encontrado")
    import csv
    import io
    from fastapi import Response

    def safe(value):
        text = "" if value is None else str(value)
        return "'" + text if text.startswith(("=", "+", "-", "@", "\t", "\r")) else text

    output = io.StringIO()
    writer = csv.writer(output, delimiter=";")
    writer.writerow(["Tipo", "Código", "Título", "Situação", "Parceiro", "Valor", "Criado em"])
    records = db.query(ERPRecord).filter_by(company_id=user.company_id, module=module).order_by(ERPRecord.created_at.desc()).limit(10000).all()
    documents = db.query(ERPDocument).filter_by(company_id=user.company_id, module=module).order_by(ERPDocument.created_at.desc()).limit(10000).all()
    for item in records:
        writer.writerow([safe(item.entity), safe(item.code), safe(item.name), safe(item.status), "", "0", safe(item.created_at)])
    for item in documents:
        writer.writerow([safe(item.kind), safe(item.number), safe(item.title), safe(item.status),
                         safe(item.partner_name), safe(item.total), safe(item.created_at)])
    return Response("\ufeff" + output.getvalue(), media_type="text/csv; charset=utf-8",
                    headers={"Content-Disposition": f"attachment; filename=cs-erp-{module}.csv"})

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

@router.patch("/estoque/reservas/{record_id}/cancelar")
def cancel_stock_reservation(record_id: int, request: Request,
                             user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    _authorize(user, ("administrador", "estoque", "comercial"))
    item = db.query(ERPRecord).filter_by(
        id=record_id, company_id=user.company_id, module="estoque",
        entity="reservas", status="ativo",
    ).with_for_update().first()
    if item is None:
        raise HTTPException(status_code=404, detail="Reserva ativa não encontrada")
    item.status = "cancelado"
    record_audit(
        db, company_id=user.company_id, user_id=user.id, action="cancelar_reserva",
        resource="estoque.reservas", resource_id=str(item.id),
        details={"codigo": item.code}, ip_address=request.client.host if request.client else None,
    )
    db.commit()
    return {"id": item.id, "situacao": item.status}

@router.patch("/{module}/{operation}/{record_id}/situacao")
def update_record_status(module: str, operation: str, record_id: int, payload: WorkflowStatus,
                         request: Request, user: User = Depends(get_current_user),
                         db: Session = Depends(get_db)):
    resource, kind, allowed_roles = _definition(module, operation)
    _authorize(user, allowed_roles)
    if resource != "record":
        raise HTTPException(status_code=409, detail="A situação deste documento deve ser alterada pela API de documentos")
    transitions = {
        "ativo": {"em_andamento", "inativo", "cancelado"},
        "em_andamento": {"pausado", "concluido", "cancelado"},
        "pausado": {"em_andamento", "cancelado"},
        "inativo": {"ativo"},
    }
    item = db.query(ERPRecord).filter_by(
        id=record_id, company_id=user.company_id, module=module, entity=kind
    ).with_for_update().first()
    if item is None:
        raise HTTPException(status_code=404, detail="Registro operacional não encontrado")
    if payload.situacao not in transitions.get(item.status, set()):
        raise HTTPException(status_code=409, detail="Transição de situação não permitida")
    previous = item.status
    item.status = payload.situacao
    record_audit(
        db, company_id=user.company_id, user_id=user.id, action="alterar_situacao",
        resource=f"{module}.{operation}", resource_id=str(item.id),
        details={"de": previous, "para": item.status},
        ip_address=request.client.host if request.client else None,
    )
    db.commit()
    db.refresh(item)
    return _result(resource, item, module, operation)

@router.get("/indicadores-resumo")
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
