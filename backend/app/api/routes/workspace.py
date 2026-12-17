from datetime import date,datetime
from decimal import Decimal
from fastapi import APIRouter,Depends,HTTPException,Query,Request,Response
from pydantic import BaseModel,ConfigDict,Field
from sqlalchemy import func,or_
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user,require_roles
from app.db.session import get_db
from app.modules.platform.models import User
from app.modules.platform.service import record_audit
from app.modules.operations.models import ERPRecord,ERPDocument,ERPNotification
router=APIRouter(prefix="/workspace",tags=["Operações empresariais"])
MODULES={"cadastros","compras","vendas","financeiro","agricultura","industria","pessoas","ativos","operacoes","administracao"}
TRANSITIONS={"rascunho":{"pendente","aprovado","cancelado"},"pendente":{"aprovado","rejeitado","cancelado","pago","recebido"},"aprovado":{"em_andamento","concluido","cancelado","faturado","pago","recebido"},"em_andamento":{"concluido","cancelado","parcial"},"parcial":{"concluido","cancelado"}}
class RecordIn(BaseModel):
 module:str=Field(min_length=2,max_length=32,pattern=r"^[a-z_]+$")
 entity:str=Field(min_length=2,max_length=48,pattern=r"^[a-z_]+$")
 code:str=Field(min_length=1,max_length=48)
 name:str=Field(min_length=2,max_length=180)
 description:str|None=None
 status:str="ativo"
 data:dict=Field(default_factory=dict)
class RecordOut(RecordIn):
 model_config=ConfigDict(from_attributes=True)
 id:int;company_id:int;created_by:int|None;created_at:datetime;updated_at:datetime
class DocumentIn(BaseModel):
 module:str=Field(min_length=2,max_length=32,pattern=r"^[a-z_]+$")
 kind:str=Field(min_length=2,max_length=48,pattern=r"^[a-z_]+$")
 number:str=Field(min_length=1,max_length=48)
 title:str=Field(min_length=2,max_length=180)
 partner_name:str|None=None
 issue_date:date|None=None
 due_date:date|None=None
 total:Decimal=Field(default=Decimal("0"),ge=0,max_digits=16,decimal_places=2)
 data:dict=Field(default_factory=dict)
class DocumentOut(DocumentIn):
 model_config=ConfigDict(from_attributes=True)
 id:int;company_id:int;status:str;created_by:int|None;created_at:datetime;updated_at:datetime
class StatusIn(BaseModel):
 status:str=Field(min_length=2,max_length=24)
def check(module):
 if module not in MODULES: raise HTTPException(404,"Módulo não encontrado")
def audit(db,u,req,action,resource,rid,details):
 record_audit(db,company_id=u.company_id,user_id=u.id,action=action,resource=resource,resource_id=str(rid),details=details,ip_address=req.client.host if req.client else None)
@router.get("/records",response_model=list[RecordOut])
def records(module:str=Query(...),entity:str|None=None,status:str|None=None,
            search:str|None=Query(default=None,max_length=120),
            limit:int=Query(default=100,ge=1,le=500),offset:int=Query(default=0,ge=0),
            user:User=Depends(get_current_user),db:Session=Depends(get_db)):
 check(module);q=db.query(ERPRecord).filter_by(company_id=user.company_id,module=module)
 if entity:q=q.filter_by(entity=entity)
 if status:q=q.filter(ERPRecord.status==status)
 if search:
  term=f"%{search.strip()}%"
  q=q.filter(or_(ERPRecord.code.ilike(term),ERPRecord.name.ilike(term),ERPRecord.description.ilike(term),ERPRecord.entity.ilike(term)))
 return q.order_by(ERPRecord.updated_at.desc(),ERPRecord.id.desc()).offset(offset).limit(limit).all()
@router.post("/records",response_model=RecordOut,status_code=201)
def create_record(p:RecordIn,req:Request,user:User=Depends(require_roles("administrador","operador","estoque","compras","comercial","financeiro","agricultura","industria","rh")),db:Session=Depends(get_db)):
 check(p.module);x=ERPRecord(company_id=user.company_id,created_by=user.id,**p.model_dump());db.add(x);db.flush();audit(db,user,req,"criar",p.module+"."+p.entity,x.id,{"codigo":x.code,"nome":x.name});db.commit();db.refresh(x);return x
@router.get("/documents",response_model=list[DocumentOut])
def documents(module:str=Query(...),status:str|None=None,kind:str|None=None,
              search:str|None=Query(default=None,max_length=120),
              due_from:date|None=None,due_to:date|None=None,
              limit:int=Query(default=100,ge=1,le=500),offset:int=Query(default=0,ge=0),
              user:User=Depends(get_current_user),db:Session=Depends(get_db)):
 check(module)
 if due_from and due_to and due_from>due_to:raise HTTPException(422,"Período de vencimento inválido")
 q=db.query(ERPDocument).filter_by(company_id=user.company_id,module=module)
 if status:q=q.filter(ERPDocument.status==status)
 if kind:q=q.filter(ERPDocument.kind==kind)
 if due_from:q=q.filter(ERPDocument.due_date>=due_from)
 if due_to:q=q.filter(ERPDocument.due_date<=due_to)
 if search:
  term=f"%{search.strip()}%"
  q=q.filter(or_(ERPDocument.number.ilike(term),ERPDocument.title.ilike(term),ERPDocument.partner_name.ilike(term),ERPDocument.kind.ilike(term)))
 return q.order_by(ERPDocument.created_at.desc(),ERPDocument.id.desc()).offset(offset).limit(limit).all()
@router.post("/documents",response_model=DocumentOut,status_code=201)
def create_document(p:DocumentIn,req:Request,user:User=Depends(require_roles("administrador","operador","compras","comercial","financeiro","agricultura","industria","rh")),db:Session=Depends(get_db)):
 check(p.module)
 if p.issue_date and p.due_date and p.due_date<p.issue_date:raise HTTPException(422,"Vencimento anterior à emissão")
 x=ERPDocument(company_id=user.company_id,created_by=user.id,**p.model_dump());db.add(x);db.flush();audit(db,user,req,"criar_documento",p.module+"."+p.kind,x.id,{"numero":x.number,"valor":str(x.total)});db.commit();db.refresh(x);return x
@router.patch("/documents/{doc_id}/status",response_model=DocumentOut)
def set_status(doc_id:int,p:StatusIn,req:Request,user:User=Depends(require_roles("administrador","operador","compras","comercial","financeiro","agricultura","industria","rh")),db:Session=Depends(get_db)):
 x=db.query(ERPDocument).filter_by(id=doc_id,company_id=user.company_id).with_for_update().first()
 if not x:raise HTTPException(404,"Documento não encontrado")
 if p.status not in TRANSITIONS.get(x.status,set()):raise HTTPException(409,"Transição de situação não permitida")
 old=x.status;x.status=p.status;audit(db,user,req,"alterar_status",x.module+"."+x.kind,x.id,{"de":old,"para":x.status});db.commit();db.refresh(x);return x
@router.get("/dashboard")
def dashboard(user:User=Depends(get_current_user),db:Session=Depends(get_db)):
 r=db.query(ERPRecord.module,func.count(ERPRecord.id)).filter_by(company_id=user.company_id).group_by(ERPRecord.module).all()
 d=db.query(ERPDocument.module,ERPDocument.status,func.count(ERPDocument.id),func.coalesce(func.sum(ERPDocument.total),0)).filter_by(company_id=user.company_id).group_by(ERPDocument.module,ERPDocument.status).all()
 n=db.query(func.count(ERPNotification.id)).filter(ERPNotification.company_id==user.company_id,ERPNotification.read.is_(False),(ERPNotification.user_id.is_(None))|(ERPNotification.user_id==user.id)).scalar() or 0
 return {"cadastros_por_modulo":{m:c for m,c in r},"documentos":[{"modulo":m,"status":s,"quantidade":c,"valor_total":str(v)} for m,s,c,v in d],"notificacoes_nao_lidas":n}
@router.get("/reports/documents.csv")
def report(module:str=Query(...),user:User=Depends(get_current_user),db:Session=Depends(get_db)):
 check(module);rows=db.query(ERPDocument).filter_by(company_id=user.company_id,module=module).order_by(ERPDocument.created_at.desc()).limit(10000).all()
 import csv,io
 f=io.StringIO();w=csv.writer(f,delimiter=";");w.writerow(["Número","Tipo","Título","Parceiro","Status","Emissão","Vencimento","Valor"])
 for x in rows:w.writerow([x.number,x.kind,x.title,x.partner_name or "",x.status,x.issue_date or "",x.due_date or "",x.total])
 return Response("\ufeff"+f.getvalue(),media_type="text/csv; charset=utf-8",headers={"Content-Disposition":f"attachment; filename=cs-erp-{module}.csv"})


def _notification_query(user:User,db:Session):
 return db.query(ERPNotification).filter(
  ERPNotification.company_id==user.company_id,
  (ERPNotification.user_id.is_(None))|(ERPNotification.user_id==user.id)
 )

@router.get("/notifications")
def notifications(unread_only:bool=False,limit:int=Query(default=50,ge=1,le=200),
                  offset:int=Query(default=0,ge=0),
                  user:User=Depends(get_current_user),db:Session=Depends(get_db)):
 q=_notification_query(user,db)
 if unread_only:q=q.filter(ERPNotification.read.is_(False))
 rows=q.order_by(ERPNotification.created_at.desc(),ERPNotification.id.desc()).offset(offset).limit(limit).all()
 return [{"id":x.id,"title":x.title,"message":x.message,"severity":x.severity,
          "read":x.read,"created_at":x.created_at,"user_id":x.user_id} for x in rows]

@router.patch("/notifications/{notification_id}/read")
def mark_notification_read(notification_id:int,user:User=Depends(get_current_user),
                           db:Session=Depends(get_db)):
 item=_notification_query(user,db).filter_by(id=notification_id).with_for_update().first()
 if item is None:raise HTTPException(404,"Notificação não encontrada")
 if not item.read:
  item.read=True
  db.commit()
  db.refresh(item)
 return {"id":item.id,"read":item.read}

@router.post("/notifications/read-all")
def mark_all_notifications_read(user:User=Depends(get_current_user),db:Session=Depends(get_db)):
 count=_notification_query(user,db).filter(ERPNotification.read.is_(False)).update(
  {ERPNotification.read:True},synchronize_session=False)
 db.commit()
 return {"atualizadas":count,"nao_lidas":0}


@router.get("/logistics/dashboard", summary="Consolidar indicadores operacionais de logística")
def logistics_dashboard(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    today = date.today()
    records = (
        db.query(ERPRecord.entity, ERPRecord.status, func.count(ERPRecord.id))
        .filter(ERPRecord.company_id == user.company_id, ERPRecord.module == "logistica")
        .group_by(ERPRecord.entity, ERPRecord.status).all()
    )
    documents = (
        db.query(ERPDocument.kind, ERPDocument.status, func.count(ERPDocument.id),
                 func.coalesce(func.sum(ERPDocument.total), 0))
        .filter(ERPDocument.company_id == user.company_id, ERPDocument.module == "logistica")
        .group_by(ERPDocument.kind, ERPDocument.status).all()
    )
    overdue = db.query(func.count(ERPDocument.id)).filter(
        ERPDocument.company_id == user.company_id, ERPDocument.module == "logistica",
        ERPDocument.due_date < today, ERPDocument.status.notin_(("concluido", "cancelado", "entregue"))
    ).scalar() or 0
    return {
        "registros": [{"entidade": entity, "situacao": status, "quantidade": count}
                      for entity, status, count in records],
        "documentos": [{"tipo": kind, "situacao": status, "quantidade": count,
                        "valor_total": str(total)} for kind, status, count, total in documents],
        "documentos_vencidos": overdue,
    }
