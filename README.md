# Tinnova Veículos

Monorepo com a solução para o desafio técnico de gerenciamento de veículos.

O **backend** é o escopo principal do desafio. O **frontend** foi desenvolvido como entrega adicional, sugerido durante a entrevista.

## Estrutura

```
tinnova-veiculos/
├── backend/    # API REST — FastAPI + Python
└── frontend/   # Interface web — React + TypeScript + Vite
```

Cada pasta possui seu próprio README com instruções detalhadas:

- [`backend/README.md`](./backend/README.md)
- [`frontend/README.md`](./frontend/README.md)

---

## Início rápido

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env   # editar SECRET_KEY
python -m app.db.seed
uvicorn app.main:app --reload
```

API disponível em: http://localhost:8000  
Documentação interativa: http://localhost:8000/docs

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Interface disponível em: http://localhost:5173

---

## Credenciais para login

| username | password | role  |
|----------|----------|-------|
| admin    | admin123 | ADMIN |
| user     | user123  | USER  |
