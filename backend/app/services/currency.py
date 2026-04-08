import httpx
from redis import asyncio as aioredis

from app.core.config import settings
from app.core.exceptions import CurrencyRateError

# Connector com o redis
redis_client = aioredis.from_url(settings.REDIS_URL, decode_responses=True)

# Chave do Cache
CACHE_KEY = "usd_brl_rate"


# Lida com a corretagem do Dolar para Real
async def get_usd_brl_rate() -> float:
    cached = await redis_client.get(CACHE_KEY)
    if cached:
        return float(cached)

    rate = await _fetch_from_awesome()
    if rate is None:
        rate = await _fetch_from_frankfurter()
    if rate is None:
        raise CurrencyRateError()

    await redis_client.setex(CACHE_KEY, settings.USD_CACHE_TTL, str(rate))
    return rate


# Pegando a cotação na API da Awesome
async def _fetch_from_awesome() -> float | None:
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(settings.AWESOME_API_URL, timeout=5)
            response.raise_for_status()
            data = response.json()
            rate = data.get("USDBRL", {}).get("bid")
            if rate is None:
                return None
            return float(rate)
    except (httpx.HTTPError, httpx.TimeoutException, ValueError):
        return None


# Pegando a cotação na API da Frankfurter
async def _fetch_from_frankfurter() -> float | None:
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(settings.FRANKFURTER_API_URL, timeout=5)
            response.raise_for_status()
            data = response.json()
            rate = data.get("rates", {}).get("BRL")
            if rate is None:
                return None
            return float(rate)
    except (httpx.HTTPError, httpx.TimeoutException, ValueError):
        return None
