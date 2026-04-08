from datetime import datetime
from typing import Optional

from sqlalchemy import Integer, String, Float, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from app.db.base import Base


class Vehicle(Base):
    __tablename__ = "veiculos"

    ALLOWED_ORDER_FIELDS = {"id", "marca", "ano", "preco_usd", "criado_em"}

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    marca: Mapped[str] = mapped_column(String, nullable=False)
    modelo: Mapped[str] = mapped_column(String, nullable=False)
    ano: Mapped[int] = mapped_column(Integer, nullable=False)
    cor: Mapped[str] = mapped_column(String, nullable=False)
    placa: Mapped[str] = mapped_column(String, nullable=False, unique=True, index=True)
    preco_usd: Mapped[float] = mapped_column(Float, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    atualizado_em: Mapped[Optional[datetime]] = mapped_column(
        DateTime, onupdate=func.now()
    )
    deletado_em: Mapped[Optional[datetime]] = mapped_column(
        DateTime, nullable=True, default=None
    )

    @classmethod
    def active(cls):
        return cls.deletado_em.is_(None)
