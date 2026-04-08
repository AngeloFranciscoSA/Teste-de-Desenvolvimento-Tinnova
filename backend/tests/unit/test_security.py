from datetime import datetime, timedelta, UTC

from jose import jwt

from app.core.config import settings
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_token,
)


def test_hash_diferente_da_senha_original():
    hashed = hash_password("minhaSenha123")
    assert hashed != "minhaSenha123"


def test_verificar_senha_original():
    hashed = hash_password("minhaSenha123")
    assert verify_password("minhaSenha123", hashed)


def test_verificar_senha_errada():
    hashed = hash_password("minhaSenha123")
    assert not verify_password("minha_senha_123", hashed)


def test_criar_token_de_usuario():
    data = {"sub": "admin"}
    token = create_access_token(data)
    payload = decode_token(token)

    assert payload.get("sub") == "admin"


def test_criar_token_de_usuario_errada():
    data = {"subs": "admin"}
    token = create_access_token(data)
    payload = decode_token(token)

    assert payload.get("sub") is None


def test_criar_token_expirado():
    payload = {
        "sub": "admin",
        "exp": datetime.now(UTC) - timedelta(minutes=1),
    }
    token = jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    resultado = decode_token(token)

    assert resultado is None
