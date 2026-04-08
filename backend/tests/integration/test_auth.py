def test_login_usuario_corretos(client):

    resp = client.post(
        "/api/v1/auth/token", data={"username": "admin", "password": "admin123"}
    )
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_login_usuario_incorreto(client):

    resp = client.post(
        "/api/v1/auth/token", data={"username": "admin", "password": "admin123456"}
    )
    assert resp.status_code == 401
    assert "access_token" not in resp.json()


def test_login_usuario_nao_existe(client):

    resp = client.post(
        "/api/v1/auth/token", data={"username": "naoexiste", "password": "qualquer"}
    )
    assert resp.status_code == 401
    assert "access_token" not in resp.json()


def test_login_usuario_sem_username(client):

    resp = client.post(
        "/api/v1/auth/token", data={"username": "", "password": "admin123"}
    )
    assert resp.status_code == 422
    assert "access_token" not in resp.json()


def test_login_usuario_sem_password(client):

    resp = client.post("/api/v1/auth/token", data={"username": "admin", "password": ""})
    assert resp.status_code == 422
    assert "access_token" not in resp.json()
