from datetime import datetime, UTC
from unittest.mock import AsyncMock, patch

import pytest
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker
from starlette.testclient import TestClient

from app.core.security import hash_password
from app.db.base import Base, get_db
from app.main import app
from app.models.user import User

engine_test = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSession = sessionmaker(bind=engine_test)


@pytest.fixture
def db():
    Base.metadata.create_all(engine_test)

    session = TestingSession()
    session.add(
        User(username="admin", password=hash_password("admin123"), roles=["admin"])
    )
    session.add(User(username="user", password=hash_password("user123")))
    session.commit()

    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(engine_test)


@pytest.fixture
def client(db):
    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db

    with patch("app.services.currency.redis_client") as mock_redis:
        mock_redis.get = AsyncMock(return_value=None)
        mock_redis.setex = AsyncMock()
        yield TestClient(app)

    app.dependency_overrides.clear()


@pytest.fixture
def admin_headers(client):
    resp = client.post(
        "/api/v1/auth/token", data={"username": "admin", "password": "admin123"}
    )
    return {"Authorization": f"Bearer {resp.json()['access_token']}"}


@pytest.fixture
def user_headers(client):
    resp = client.post(
        "/api/v1/auth/token", data={"username": "user", "password": "user123"}
    )
    return {"Authorization": f"Bearer {resp.json()['access_token']}"}


@pytest.fixture
def veiculo(db):
    from app.models.vehicle import Vehicle

    v = Vehicle(
        marca="Toyota",
        modelo="Corolla",
        ano=datetime.now(UTC).year,
        cor="Azul",
        placa="ABC1234",
        preco_usd=20000.0,
    )
    db.add(v)
    db.commit()
    db.refresh(v)
    return v
