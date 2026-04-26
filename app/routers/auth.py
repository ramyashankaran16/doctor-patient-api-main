# auth

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter(prefix="/auth", tags=["Auth"])


class LoginRequest(BaseModel):
    email: str


@router.post("/login")
def login(data: LoginRequest):
    if not data.email:
        raise HTTPException(status_code=400, detail="Email required")

    token = create_access_token({"sub": data.email})

    return {
        "access_token": token,
        "token_type": "bearer"
    }