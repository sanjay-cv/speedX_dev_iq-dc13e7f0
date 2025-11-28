from fastapi import APIRouter, Depends, HTTPException, status, Form
from app.models import User
from app.auth import get_current_user
from typing import List

router = APIRouter()

# For demo, in-memory users
USERS = {
    "admin@example.com": {"userId": "u1", "role": "admin", "accountId": "acct001", "email": "admin@example.com", "enabled": True, "password": "admin"},
    "rep@example.com": {"userId": "u2", "role": "rep", "accountId": "acct001", "email": "rep@example.com", "enabled": True, "password": "rep"}
}

from jose import jwt
import os
JWT_SECRET = os.getenv("JWT_SECRET", "supersecret")
ALGORITHM = "HS256"

@router.post("/token")
def login(email: str = Form(...), password: str = Form(...)):
    user = USERS.get(email)
    if not user or user["password"] != password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = jwt.encode({"sub": user["userId"], "role": user["role"]}, JWT_SECRET, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me", response_model=User)
def me(user=Depends(get_current_user)):
    for u in USERS.values():
        if u["userId"] == user["user_id"]:
            return User(**u)
    raise HTTPException(404, detail="User not found")
