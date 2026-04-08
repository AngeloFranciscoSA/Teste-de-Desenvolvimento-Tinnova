from app.core.security import hash_password
from app.db.base import SessionLocal
from app.models.user import User

usuarios = [
    {"username": "admin", "password": hash_password("admin123"), "roles": ["admin"]},
    {"username": "user", "password": hash_password("user123"), "roles": []},
]


def seed_usuarios():
    db = SessionLocal()
    try:
        for usuario in usuarios:
            existing = (
                db.query(User).filter(User.username == usuario["username"]).first()
            )
            if existing:
                continue
            db.add(User(**usuario))
        db.commit()
        print(f"{len(usuarios)} usuários inseridos com sucesso")
    finally:
        db.close()
