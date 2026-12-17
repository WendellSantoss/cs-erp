from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field

class CompanyRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    slug: str
    active: bool
    created_at: datetime

class BranchCreate(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    code: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9_-]+$")
    city: str | None = Field(default=None, max_length=100)
    state: str | None = Field(default=None, min_length=2, max_length=2)

class BranchRead(BranchCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    company_id: int
    active: bool
    created_at: datetime

class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)
    branch_id: int | None = None
    role: str = "operador"

class UserRead(BaseModel):
    id: int
    company_id: int
    branch_id: int | None
    name: str
    email: EmailStr
    active: bool
    created_at: datetime
    roles: list[str] = []

class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int

class CurrentUser(BaseModel):
    id: int
    company_id: int
    branch_id: int | None
    name: str
    email: EmailStr
    roles: list[str]
    is_superuser: bool
