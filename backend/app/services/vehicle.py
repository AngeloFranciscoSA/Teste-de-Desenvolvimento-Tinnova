from sqlalchemy.orm import Session

from app.core.exceptions import VehicleNotFoundError, VehicleDuplicatePlateError
from app.models.vehicle import Vehicle
from app.repositories.vehicle import VehicleRepository
from app.schemas.vehicle import VehicleCreate, VehicleUpdate, VehiclePatch
from app.services.currency import get_usd_brl_rate


class VehicleService:
    def __init__(self, db: Session):
        self.repository = VehicleRepository(db)

    async def get_all(
        self,
        marca: str | None = None,
        ano: int | None = None,
        cor: str | None = None,
        preco_minimo: float | None = None,
        preco_maximo: float | None = None,
        skip: int = 0,
        limit: int = 100,
        ordenar_por: str = "id",
    ) -> dict:

        vehicles, total = self.repository.get_all(
            marca=marca,
            ano=ano,
            cor=cor,
            preco_minimo=preco_minimo,
            preco_maximo=preco_maximo,
            skip=skip,
            limit=limit,
            ordenar_por=ordenar_por,
        )

        return {"total": total, "items": vehicles}

    async def get_by_id(self, vehicle_id: int) -> Vehicle:
        vehicle_db = self.repository.get_by_id(vehicle_id)

        if not vehicle_db:
            raise VehicleNotFoundError(vehicle_id)

        return vehicle_db

    async def create(self, data: VehicleCreate) -> Vehicle:
        existing = self.repository.get_by_placa(data.placa)

        if existing:
            raise VehicleDuplicatePlateError(data.placa)

        usd_rate = await get_usd_brl_rate()
        preco_usd = round(data.preco_brl / usd_rate, 2)

        new_vehicle = Vehicle(
            marca=data.marca,
            modelo=data.modelo,
            ano=data.ano,
            cor=data.cor,
            placa=data.placa.upper(),
            preco_usd=preco_usd,
        )

        return self.repository.create(new_vehicle)

    async def update(self, vehicle_id: int, data: VehicleUpdate) -> Vehicle:
        db_vehicle = self.repository.get_by_id(vehicle_id)

        if db_vehicle is None:
            raise VehicleNotFoundError(vehicle_id)

        existing = self.repository.get_by_placa(data.placa)

        if existing and existing.id != vehicle_id:
            raise VehicleDuplicatePlateError(data.placa)

        usd_rate = await get_usd_brl_rate()
        preco_usd = round(data.preco_brl / usd_rate, 2)

        db_vehicle.marca = data.marca
        db_vehicle.modelo = data.modelo
        db_vehicle.ano = data.ano
        db_vehicle.cor = data.cor
        db_vehicle.placa = data.placa.upper()
        db_vehicle.preco_usd = preco_usd

        return self.repository.update(db_vehicle)

    async def patch(self, vehicle_id: int, data: VehiclePatch) -> Vehicle:
        db_vehicle = await self.get_by_id(vehicle_id)

        if data.placa is not None:
            existing = self.repository.get_by_placa(data.placa)

            if existing and existing.id != vehicle_id:
                raise VehicleDuplicatePlateError(data.placa)

            db_vehicle.placa = data.placa.upper()

        if data.preco_brl is not None:
            usd_rate = await get_usd_brl_rate()
            db_vehicle.preco_usd = round(data.preco_brl / usd_rate, 2)

        if data.marca is not None:
            db_vehicle.marca = data.marca

        if data.modelo is not None:
            db_vehicle.modelo = data.modelo

        if data.ano is not None:
            db_vehicle.ano = data.ano

        if data.cor is not None:
            db_vehicle.cor = data.cor

        return self.repository.update(db_vehicle)

    async def delete(self, vehicle_id: int) -> Vehicle:
        db_vehicle = await self.get_by_id(vehicle_id)
        return self.repository.delete(db_vehicle)

    def report_by_marca(self) -> list[dict]:
        return self.repository.report_by_marca()
