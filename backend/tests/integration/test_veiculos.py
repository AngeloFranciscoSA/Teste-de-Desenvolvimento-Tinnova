from datetime import datetime, UTC
from unittest.mock import patch, AsyncMock

import pytest


@pytest.fixture(autouse=True)
def mock_usd_rate():
    with patch("app.services.vehicle.get_usd_brl_rate", new=AsyncMock(return_value=5)):
        yield


def test_veiculos_retornando_lista_completa_admin(client, admin_headers):

    resp = client.get("/api/v1/veiculos", headers=admin_headers)
    assert resp.status_code == 200
    assert "total" in resp.json()
    assert "items" in resp.json()


def test_veiculos_retornando_lista_completa_sem_autenticacao(client):

    resp = client.get("/api/v1/veiculos")
    assert resp.status_code == 401


def test_veiculos_busca_por_id_sucesso(client, admin_headers, veiculo):

    resp = client.get(f"/api/v1/veiculos/{veiculo.id}", headers=admin_headers)
    assert resp.status_code == 200
    assert resp.json()["id"] == veiculo.id
    assert resp.json()["placa"] == "ABC1234"


def test_veiculos_busca_por_id_sem_sucesso(client, admin_headers):

    resp = client.get("/api/v1/veiculos/9999", headers=admin_headers)
    assert resp.status_code == 404


def test_cadastro_veiculo_sucesso_admin(client, admin_headers):

    resp = client.post(
        "/api/v1/veiculos",
        json={
            "marca": "Honda",
            "modelo": "Civic",
            "placa": "QYE66243",
            "cor": "Vermelho",
            "ano": 2025,
            "preco_brl": 230000.0,
        },
        headers=admin_headers,
    )
    assert resp.status_code == 201
    assert resp.json()["marca"] == "Honda"
    assert resp.json()["modelo"] == "Civic"


def test_cadastro_veiculo_negado_user(client, user_headers):

    resp = client.post(
        "/api/v1/veiculos",
        json={
            "marca": "Honda",
            "modelo": "Civic",
            "placa": "QYE66243",
            "cor": "Vermelho",
            "ano": 2025,
            "preco_brl": 230000.0,
        },
        headers=user_headers,
    )
    assert resp.status_code == 403


def test_cadastro_veiculo_placa_duplicada(client, admin_headers, veiculo):

    resp = client.post(
        "/api/v1/veiculos",
        json={
            "marca": "Honda",
            "modelo": "Civic",
            "placa": "ABC1234",
            "cor": "Vermelho",
            "ano": 2025,
            "preco_brl": 230000.0,
        },
        headers=admin_headers,
    )
    assert resp.status_code == 409
    assert "detail" in resp.json()


def test_atualizar_veiculo_sucesso(client, admin_headers, veiculo):
    resp = client.put(
        f"/api/v1/veiculos/{veiculo.id}",
        json={
            "marca": "Honda",
            "modelo": "Civic",
            "placa": "QYE66243",
            "cor": "Vermelho",
            "ano": 2025,
            "preco_brl": 230000.0,
        },
        headers=admin_headers,
    )

    assert resp.status_code == 200
    assert resp.json()["marca"] == "Honda"
    assert resp.json()["modelo"] == "Civic"


def test_atualizar_veiculo_nao_existe(client, admin_headers, veiculo):
    resp = client.put(
        "/api/v1/veiculos/9999",
        json={
            "marca": "Honda",
            "modelo": "Civic",
            "placa": "ZZZ9999",
            "cor": "Azul",
            "ano": 2022,
            "preco_brl": 100000.0,
        },
        headers=admin_headers,
    )
    assert resp.status_code == 404


def test_deletar_veiculo(client, admin_headers, veiculo):
    resp = client.delete(f"/api/v1/veiculos/{veiculo.id}", headers=admin_headers)
    assert resp.status_code == 200


def test_buscar_veiculo_deletado(client, admin_headers, veiculo):
    client.delete(f"/api/v1/veiculos/{veiculo.id}", headers=admin_headers)
    resp = client.get(f"/api/v1/veiculos/{veiculo.id}", headers=admin_headers)
    assert resp.status_code == 404


def test_buscar_veiculo_filtros_marca_e_ano(client, admin_headers, veiculo):
    resp = client.get(
        "/api/v1/veiculos",
        params={"marca": "Toyota", "ano": datetime.now(UTC).year},
        headers=admin_headers,
    )
    assert resp.status_code == 200
    assert resp.json()["items"][0]["marca"] == "Toyota"
    assert resp.json()["items"][0]["ano"] == datetime.now(UTC).year


def test_buscar_veiculo_nao_existe_e_mensagem_de_erro(client, admin_headers):
    resp = client.get("/api/v1/veiculos/9999", headers=admin_headers)
    assert resp.status_code == 404
    assert "detail" in resp.json()
