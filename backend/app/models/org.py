
from typing import Optional
from pydantic import BaseModel, EmailStr

class OrganizationModel(BaseModel):
    organization_name: str
    org_collection: str
    admin_email: EmailStr
    hashed_password: str
