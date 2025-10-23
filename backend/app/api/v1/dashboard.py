from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from app.core.config import settings
from app.services.coingecko import get_crypto_price  # твой существующий сервис

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return user_id
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.get("/dashboard")
async def dashboard(user_id: str = Depends(get_current_user)):
    price_data = await get_crypto_price("the-open-network")
    if not price_data:
        raise HTTPException(status_code=500, detail="Failed to fetch price")

    return {
        "user_id": user_id,
        "ton_price_usd": price_data["usd"],
        "message": "Welcome to your crypto dashboard!"
    }