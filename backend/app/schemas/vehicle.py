from pydantic import BaseModel, field_validator
from datetime import datetime


class VehicleBase(BaseModel):
    marca: str
    modelo: str
    ano: int
    cor: str
    placa: str
    preco_brl: float

    @field_validator("ano")
    @classmethod
    def validate_ano(cls, ano: int) -> int:
        if ano < 1886 or ano > datetime.now().year + 1:
            raise ValueError("Ano inválido")
        return ano

    @field_validator("preco_brl")
    @classmethod
    def validate_preco(cls, preco_brl: float) -> float:
        if preco_brl <= 0:
            raise ValueError("O preço deve ser maior que zero")
        return preco_brl

    @field_validator("placa")
    @classmethod
    def validate_placa(cls, placa: str) -> str:
        return placa.upper().strip()


class VehicleCreate(VehicleBase):
    pass


class VehicleUpdate(VehicleBase):
    pass


class VehiclePatch(VehicleBase):
    marca: str | None = None
    modelo: str | None = None
    ano: int | None = None
    cor: str | None = None
    placa: str | None = None
    preco_brl: float | None = None


class VehicleResponse(BaseModel):
    id: int
    marca: str
    modelo: str
    ano: int
    cor: str
    placa: str
    preco_usd: float
    criado_em: datetime
    atualizado_em: datetime | None

    model_config = {"from_attributes": True}


class VehicleListResponse(BaseModel):
    total: int
    items: list[VehicleResponse]
