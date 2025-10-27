from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, Field, constr
from app.db.clickhouse import client
from app.core.security import get_password_hash, verify_password, create_access_token

router = APIRouter()


class UserCreate(BaseModel):
    email: str = Field(..., description="User email address")
    password: constr(min_length=8, max_length=72) = Field(..., description="Password (8–72 chars)")


@router.post("/register")
def register(user: UserCreate):
    
    if client is None:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable. Please try again later."
        )

    try:
        client.query("EXISTS TABLE crypto.users")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database not initialized: {e}")

    result = client.query(
        "SELECT email FROM crypto.users WHERE email = %(email)s",
        parameters={"email": user.email}
    )
    if result.result_rows:
        raise HTTPException(status_code=400, detail="Email already registered")

    try:
        hashed_pw = get_password_hash(str(user.password))
    except ValueError as e:
        # Ошибка bcrypt (например, длина > 72 байт)
        raise HTTPException(status_code=400, detail=str(e))

    try:
        client.insert(
            "crypto.users",
            [[user.email, hashed_pw]],
            column_names=["email", "password_hash"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database insert error: {e}")

    return {"msg": "User created successfully"}


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    
    if client is None:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable. Please try again later."
        )

    try:
        client.query("EXISTS TABLE crypto.users")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database not initialized: {e}")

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