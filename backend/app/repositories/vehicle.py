from datetime import datetime, timezone
from typing import Any

from sqlalchemy import func, cast, String, Integer
from sqlalchemy.orm import Session

from app.models.vehicle import Vehicle


class VehicleRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(
        self,
        marca: str | None = None,
        ano: int | None = None,
        cor: str | None = None,
        preco_minimo: float | None = None,
        preco_maximo: float | None = None,
        skip: int = 0,
        limit: int = 100,
        ordenar_por: str = "id",
    ) -> tuple[list[Vehicle], int]:

        query = self.db.query(Vehicle).filter(Vehicle.active())

        if marca:
            query = query.filter(cast(Vehicle.marca, String).ilike(f"%{marca}%"))
        if ano:
            query = query.filter(cast(Vehicle.ano, Integer) == ano)
        if cor:
            query = query.filter(cast(Vehicle.cor, String).ilike(f"%{cor}%"))
        if preco_minimo is not None:
            query = query.filter(Vehicle.preco_usd >= preco_minimo)
        if preco_maximo is not None:
            query = query.filter(Vehicle.preco_usd <= preco_maximo)

        total = query.count()

        field = ordenar_por if ordenar_por in Vehicle.ALLOWED_ORDER_FIELDS else "id"
        order_column = getattr(Vehicle, field)
        query = query.order_by(order_column).offset(skip).limit(limit).all()

        return query, total

    def get_by_id(self, vehicle_id: int) -> Any:
        return (
            self.db.query(Vehicle)
            .filter(  # type: ignore
                Vehicle.id == vehicle_id, Vehicle.active()
            )
            .first()
        )

    def get_by_placa(self, placa: str) -> Any:
        return (
            self.db.query(Vehicle)
            .filter(  # type: ignore
                Vehicle.placa == placa.upper()
            )
            .first()
        )

    def create(self, db_vehicle: Vehicle) -> Vehicle:
        self.db.add(db_vehicle)
        self.db.commit()
        self.db.refresh(db_vehicle)
        return db_vehicle

    def update(self, db_vehicle: Any) -> Any:
        self.db.commit()
        self.db.refresh(db_vehicle)
        return db_vehicle

    def delete(self, db_vehicle: Any) -> Any:
        db_vehicle.deletado_em = datetime.now(timezone.utc).replace(tzinfo=None)
        self.db.commit()
        self.db.refresh(db_vehicle)
        return db_vehicle

    def report_by_marca(self) -> list[dict]:
        rows = (
            self.db.query(Vehicle.marca, func.count(Vehicle.id).label("total"))
            .filter(Vehicle.active())
            .group_by(Vehicle.marca)
            .all()
        )

        return [{"marca": row.marca, "total": row.total} for row in rows]
