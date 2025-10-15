from fastapi import APIRouter, Query, HTTPException
from typing import List
from app.services.coingecko import get_crypto_prices

router = APIRouter()

@router.get("/prices")
async def get_prices(
    ids: List[str] = Query(["bitcoin", "ethereum"]),
    vs_currencies: List[str] = Query(["usd"])
):
    try:
        prices = await get_crypto_prices(ids, vs_currencies)
        return {"prices": prices}
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Failed to fetch prices: {str(e)}")
