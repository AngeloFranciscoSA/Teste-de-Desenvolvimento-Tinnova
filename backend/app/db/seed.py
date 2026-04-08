import asyncio

from app.db.base import Base, engine
from app.db.seeders.usuarios import seed_usuarios
from app.db.seeders.veiculos import seed_veiculos
from app.services.currency import get_usd_brl_rate

Base.metadata.create_all(bind=engine)


async def seed():
    # Seeders de Usários
    seed_usuarios()

    # Cotação atual do dolar + Seeders de Veiculos
    usd_rate = await get_usd_brl_rate()
    await seed_veiculos(usd_rate)

    # Cache Redis
    from app.services.currency import redis_client

    await redis_client.aclose()


if __name__ == "__main__":
    asyncio.run(seed())
