from pydantic import BaseModel
from typing import Optional

class OrgCreateSchema(BaseModel):
    organization_name: str
    email: str
    password: str

class OrgUpdateSchema(BaseModel):
    organization_name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None

