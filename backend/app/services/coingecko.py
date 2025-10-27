import httpx
from app.core.config import settings
from app.core.logger import logger

COINGECKO_URL = f"{settings.coingecko_api_url}/simple/price"

async def get_crypto_prices(crypto_ids: list[str], vs_currencies: list[str]) -> dict:

    params = {
        "ids": ",".join(crypto_ids),
        "vs_currencies": ",".join(vs_currencies)
    }
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(COINGECKO_URL, params=params)
            response.raise_for_status()
            data = response.json()
            logger.info(f"Fetched prices for {crypto_ids}")
            return data
    except Exception as e:
        logger.error(f"CoinGecko request Failed: {e}")
        raise

async def get_crypto_price(crypto_id: str, vs_currency: str = "usd") -> float:
    prices = await get_crypto_prices([crypto_id], [vs_currency])
    return prices[crypto_id][vs_currency]