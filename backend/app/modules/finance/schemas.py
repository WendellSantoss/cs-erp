from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, model_validator


class FinancialAccountCreate(BaseModel):
    code: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    name: str = Field(min_length=2, max_length=120)
    kind: str = Field(default="corrente", pattern=r"^(corrente|poupanca|caixa|investimento)$")
    opening_balance: Decimal = Field(default=Decimal("0"), max_digits=16, decimal_places=2)


class FinancialAccountRead(FinancialAccountCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    company_id: int
    active: bool
    created_at: datetime


class FinancialEntryCreate(BaseModel):
    account_id: int | None = None
    entry_type: str = Field(pattern=r"^(pagar|receber)$")
    description: str = Field(min_length=2, max_length=180)
    category: str = Field(min_length=2, max_length=80)
    partner_name: str | None = Field(default=None, max_length=180)
    document_number: str | None = Field(default=None, max_length=48)
    issue_date: date
    due_date: date
    amount: Decimal = Field(gt=0, max_digits=16, decimal_places=2)
    notes: str | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.issue_date:
            raise ValueError("The due date cannot be earlier than the issue date.")
        return self


class FinancialEntryRead(FinancialEntryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    company_id: int
    settled_at: date | None
    status: str
    created_by: int | None
    created_at: datetime
    updated_at: datetime


class FinancialSettlement(BaseModel):
    settled_at: date = Field(default_factory=date.today)
