from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.api.v1.router import router
from app.core.exceptions import (
    VehicleNotFoundError,
    VehicleDuplicatePlateError,
    CurrencyRateError,
)
from app.db.base import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.include_router(router, prefix="/api/v1")


@app.exception_handler(VehicleNotFoundError)
async def vehicle_not_found_handler(request: Request, exc: VehicleNotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(VehicleDuplicatePlateError)
async def duplicate_plate_handler(request: Request, exc: VehicleDuplicatePlateError):
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.exception_handler(CurrencyRateError)
async def currency_rate_handler(request: Request, exc: CurrencyRateError):
    return JSONResponse(status_code=503, content={"detail": str(exc)})
