from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.base import get_db
from app.services.vehicle import VehicleService
from app.schemas.vehicle import (
    VehicleCreate,
    VehicleUpdate,
    VehiclePatch,
    VehicleResponse,
    VehicleListResponse,
)
from app.core.auth import get_current_user, require_admin

router = APIRouter()


@router.get("", response_model=VehicleListResponse)
async def get_all(
    marca: str | None = Query(default=None),
    ano: int | None = Query(default=None),
    cor: str | None = Query(default=None),
    minPreco: float | None = Query(default=None),
    maxPreco: float | None = Query(default=None),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    ordenar_por: str = Query(default="id"),
    db: Session = Depends(get_db),
    _: dict = Depends(get_current_user),
):

    return await VehicleService(db).get_all(
        marca=marca,
        ano=ano,
        cor=cor,
        preco_minimo=minPreco,
        preco_maximo=maxPreco,
        skip=skip,
        limit=limit,
        ordenar_por=ordenar_por,
    )


@router.get("/relatorios/por-marca")
def report_by_brand(
    db: Session = Depends(get_db),
    _: dict = Depends(get_current_user),
):
    return VehicleService(db).report_by_marca()


@router.get("/{veiculo_id}", response_model=VehicleResponse)
async def get_by_id(
    veiculo_id: int,
    db: Session = Depends(get_db),
    _: dict = Depends(get_current_user),
):
    return await VehicleService(db).get_by_id(veiculo_id)


@router.post("", response_model=VehicleResponse, status_code=201)
async def create(
    data: VehicleCreate,
    db: Session = Depends(get_db),
    _: dict = Depends(require_admin),
):
    return await VehicleService(db).create(data)


@router.put("/{veiculo_id}", response_model=VehicleResponse)
async def update(
    veiculo_id: int,
    data: VehicleUpdate,
    db: Session = Depends(get_db),
    _: dict = Depends(require_admin),
):
    return await VehicleService(db).update(veiculo_id, data)


@router.patch("/{veiculo_id}", response_model=VehicleResponse)
async def patch(
    veiculo_id: int,
    data: VehiclePatch,
    db: Session = Depends(get_db),
    _: dict = Depends(require_admin),
):
    return await VehicleService(db).patch(veiculo_id, data)


@router.delete("/{veiculo_id}", response_model=VehicleResponse)
async def delete(
    veiculo_id: int,
    db: Session = Depends(get_db),
    _: dict = Depends(require_admin),
):
    return await VehicleService(db).delete(veiculo_id)
