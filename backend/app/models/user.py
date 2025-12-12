# app/models/user.py

from pydantic import BaseModel, EmailStr

class AdminUser(BaseModel):
    email: EmailStr
    password: str
