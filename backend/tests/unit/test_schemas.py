from datetime import UTC, datetime

import pytest

from app.schemas.vehicle import VehicleCreate, VehiclePatch


def test_cadastro_placa_virar_minuscula():
    veiculo = VehicleCreate(
        marca="Toyota",
        modelo="Corolla",
        ano=2022,
        cor="Azul",
        placa="abc1234",
        preco_brl=120000.0,
    )

    assert veiculo.placa == "ABC1234"


def test_cadastro_veiculo_com_ano_maior_que_minimo():
    with pytest.raises(ValueError):
        VehicleCreate(
            marca="Toyota",
            modelo="Corolla",
            ano=1800,
            cor="Azul",
            placa="abc1234",
            preco_brl=120000.0,
        )


def test_cadastro_veiculo_com_ano_maior_que_maximo():
    with pytest.raises(ValueError):
        VehicleCreate(
            marca="Toyota",
            modelo="Corolla",
            ano=datetime.now(UTC).year + 2,
            cor="Azul",
            placa="abc1234",
            preco_brl=120000.0,
        )


def test_cadastro_veiculo_com_preco_zero():
    with pytest.raises(ValueError):
        VehicleCreate(
            marca="Toyota",
            modelo="Corolla",
            ano=datetime.now(UTC).year,
            cor="Azul",
            placa="abc1234",
            preco_brl=0,
        )


def test_cadastro_veiculo_com_preco_negativo():
    with pytest.raises(ValueError):
        VehicleCreate(
            marca="Toyota",
            modelo="Corolla",
            ano=datetime.now(UTC).year,
            cor="Azul",
            placa="abc1234",
            preco_brl=-1,
        )


def test_atualizar_veiculo_sem_campos_e_valido():
    patch = VehiclePatch()
    assert patch.marca is None
    assert patch.modelo is None
    assert patch.ano is None
    assert patch.cor is None
    assert patch.preco_brl is None
