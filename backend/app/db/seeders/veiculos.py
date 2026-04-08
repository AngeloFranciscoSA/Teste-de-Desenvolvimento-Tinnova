from app.db.base import SessionLocal
from app.models.vehicle import Vehicle

veiculos = [
    {
        "marca": "Toyota",
        "modelo": "Corolla",
        "ano": 2022,
        "cor": "Prata",
        "placa": "ABC1234",
        "preco_brl": 120000,
    },
    {
        "marca": "Honda",
        "modelo": "Civic",
        "ano": 2021,
        "cor": "Preto",
        "placa": "DEF5678",
        "preco_brl": 115000,
    },
    {
        "marca": "Chevrolet",
        "modelo": "Onix",
        "ano": 2023,
        "cor": "Branco",
        "placa": "GHI9012",
        "preco_brl": 85000,
    },
    {
        "marca": "Volkswagen",
        "modelo": "Golf",
        "ano": 2020,
        "cor": "Azul",
        "placa": "JKL3456",
        "preco_brl": 110000,
    },
    {
        "marca": "Ford",
        "modelo": "Mustang",
        "ano": 2022,
        "cor": "Vermelho",
        "placa": "MNO7890",
        "preco_brl": 350000,
    },
    {
        "marca": "Toyota",
        "modelo": "Hilux",
        "ano": 2023,
        "cor": "Cinza",
        "placa": "PQR1234",
        "preco_brl": 280000,
    },
    {
        "marca": "Honda",
        "modelo": "HR-V",
        "ano": 2021,
        "cor": "Branco",
        "placa": "STU5678",
        "preco_brl": 145000,
    },
    {
        "marca": "Chevrolet",
        "modelo": "Tracker",
        "ano": 2022,
        "cor": "Prata",
        "placa": "VWX9012",
        "preco_brl": 130000,
    },
]


async def seed_veiculos(usd_rate: float):
    db = SessionLocal()
    try:
        for data in veiculos:
            existing = db.query(Vehicle).filter(Vehicle.placa == data["placa"]).first()
            if existing:
                continue
            db.add(
                Vehicle(
                    marca=data["marca"],
                    modelo=data["modelo"],
                    ano=data["ano"],
                    cor=data["cor"],
                    placa=data["placa"],
                    preco_usd=round(data["preco_brl"] / usd_rate, 2),
                )
            )
        db.commit()
        print(f"{len(veiculos)} veículos inseridos com sucesso.")
    finally:
        db.close()
