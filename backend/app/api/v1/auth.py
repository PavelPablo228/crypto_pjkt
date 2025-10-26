from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic_settings import BaseSettings
from app.db.clickhouse import client
from app.core.security import get_password_hash, verify_password, create_access_token
from typing import Optional
from pydantic import BaseModel

router = APIRouter()

class UserCreate(BaseModel):
    email: str
    password: str

@router.post("/register")
def register(user: UserCreate):
    result = client.query(
        "SELECT email FROM crypto.users WHERE email = %(email)s",
        parameters={"email": user.email}
    )
    if result.result_rows:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = get_password_hash(user.password)
    client.insert(
        "crypto.users",
        [[user.email, hashed_pw]],
        column_names=["email", "password_hash"]
    )
    return {"msg": "User created"}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    result = client.query(
        "SELECT id, password_hash FROM crypto.users WHERE email = %(email)s",
        parameters={"email": form_data.username}
    )
    if not result.result_rows:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    user_id, hashed_pw = result.result_rows[0]
    if not verify_password(form_data.password, hashed_pw):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    access_token = create_access_token(data={"sub": str(user_id)})
    return {"access_token": access_token, "token_type": "bearer"}