from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

router = APIRouter(prefix="/org")

# tells OpenAPI the token endpoint and creates the Authorize UI
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/admin/login")


# a helper dependency to decode/verify token (you may already have one — adapt if needed)
async def get_current_org(token: str = Depends(oauth2_scheme)) -> dict:
    # If you already have AuthHandler that verifies token and returns the payload,
    # use that here instead. Example:
    # payload = AuthHandler.verify_token(token)
    # return payload
    #
    # For a minimal example (replace with your real verification):
    from app.utils.auth import AuthHandler  # or wherever your AuthHandler lives
    payload = AuthHandler.verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    return payload


@router.post("/create")
async def create_org(payload: dict):
    # Keep your existing create-org logic here (this endpoint usually stays public)
    return {"message": "create placeholder"}


@router.get("/get")
async def get_org(organization_name: str, user: dict = Depends(get_current_org)):
    if user.get("org_name") != organization_name:
        raise HTTPException(403, "Unauthorized")
    # your real code to fetch org
    return {"organization_name": organization_name}


@router.put("/update")
async def update_org(organization_name: str, data: dict, user: dict = Depends(get_current_org)):
    if user.get("org_name") != organization_name:
        raise HTTPException(403, "Unauthorized")
    # your real update logic
    return {"message": "Organization updated"}


@router.delete("/delete")
async def delete_org(organization_name: str, user: dict = Depends(get_current_org)):
    if user.get("org_name") != organization_name:
        raise HTTPException(403, "Unauthorized")
    # your real delete logic
    return {"message": "Organization deleted"}

