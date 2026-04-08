from fastapi import APIRouter
from app.api.v1.endpoints import auth, vehicles

router = APIRouter()

router.include_router(auth.router, prefix="/auth", tags=["Auth"])
router.include_router(vehicles.router, prefix="/veiculos", tags=["Veículos"])
