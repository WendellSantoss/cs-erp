from datetime import datetime
from decimal import Decimal
from sqlalchemy import Boolean,Date,DateTime,ForeignKey,Index,JSON,Numeric,String,Text,func
from sqlalchemy.orm import Mapped,mapped_column
from app.db.base import Base
class ERPRecord(Base):
 __tablename__="erp_records"
 __table_args__=(Index("ix_erp_records_company_module_entity","company_id","module","entity"),)
 id:Mapped[int]=mapped_column(primary_key=True)
 company_id:Mapped[int]=mapped_column(ForeignKey("companies.id",ondelete="CASCADE"),index=True)
 module:Mapped[str]=mapped_column(String(32),nullable=False)
 entity:Mapped[str]=mapped_column(String(48),nullable=False)
 code:Mapped[str]=mapped_column(String(48),nullable=False)
 name:Mapped[str]=mapped_column(String(180),nullable=False)
 description:Mapped[str|None]=mapped_column(Text)
 status:Mapped[str]=mapped_column(String(24),default="ativo",nullable=False)
 data:Mapped[dict]=mapped_column(JSON,default=dict,nullable=False)
 created_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
 created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
 updated_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)
class ERPDocument(Base):
 __tablename__="erp_documents"
 __table_args__=(Index("ix_erp_documents_company_module_status","company_id","module","status"),)
 id:Mapped[int]=mapped_column(primary_key=True)
 company_id:Mapped[int]=mapped_column(ForeignKey("companies.id",ondelete="CASCADE"),index=True)
 module:Mapped[str]=mapped_column(String(32),nullable=False)
 kind:Mapped[str]=mapped_column(String(48),nullable=False)
 number:Mapped[str]=mapped_column(String(48),nullable=False)
 title:Mapped[str]=mapped_column(String(180),nullable=False)
 partner_name:Mapped[str|None]=mapped_column(String(180))
 status:Mapped[str]=mapped_column(String(24),default="rascunho",nullable=False)
 issue_date:Mapped[datetime.date|None]=mapped_column(Date)
 due_date:Mapped[datetime.date|None]=mapped_column(Date)
 total:Mapped[Decimal]=mapped_column(Numeric(16,2),default=0,nullable=False)
 data:Mapped[dict]=mapped_column(JSON,default=dict,nullable=False)
 created_by:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="SET NULL"))
 created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
 updated_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now(),nullable=False)
class ERPNotification(Base):
 __tablename__="erp_notifications"
 id:Mapped[int]=mapped_column(primary_key=True)
 company_id:Mapped[int]=mapped_column(ForeignKey("companies.id",ondelete="CASCADE"),index=True)
 user_id:Mapped[int|None]=mapped_column(ForeignKey("users.id",ondelete="CASCADE"),index=True)
 title:Mapped[str]=mapped_column(String(180),nullable=False)
 message:Mapped[str]=mapped_column(Text,nullable=False)
 severity:Mapped[str]=mapped_column(String(16),default="info",nullable=False)
 read:Mapped[bool]=mapped_column(Boolean,default=False,nullable=False)
 created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
