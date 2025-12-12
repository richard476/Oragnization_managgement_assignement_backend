# app/routes/auth_routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.utils.database import master_db
from app.utils.hashing import Hash
from app.utils.auth import AuthHandler

router = APIRouter(prefix="/admin", tags=["Auth"])

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    OAuth2 password flow expects form-encoded fields:
      - username
      - password
    Swagger's "Authorize" sends those fields for the token endpoint.
    """
    # find organization by name (we use username field for organization_name)
    org = await master_db.organizations.find_one(
        {"organization_name": form_data.username}
    )
    if not org:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    # verify password (Hash.verify_password should return bool)
    if not Hash.verify_password(form_data.password, org.get("password", "")):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    # create JWT (adjust payload keys to what your AuthHandler expects)
    payload = {"org_name": org["organization_name"], "email": org.get("email")}
    token = AuthHandler.encode_token(payload)

    return {"access_token": token, "token_type": "bearer"}
