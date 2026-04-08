# Tinnova Veículos - Backend

API REST para gerenciamento de veículos, desenvolvida com FastAPI.


## Tecnologias

- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy](https://www.sqlalchemy.org/)
- [SQLite](https://www.sqlite.org/)
- [Pydantic v2](https://docs.pydantic.dev/)
- [Redis](https://redis.io/)
- [PyJWT](https://pyjwt.readthedocs.io/)
- [Pytest](https://pytest.org/)
- [Ruff](https://docs.astral.sh/ruff/)

---

## Pré-requisitos
- Python 3.12+
- Redis rodando localmente ou via Docker

---

## Instalação

```bash
# Instalar dependências de produção
pip install -r requirements.txt

# Instalar dependências de desenvolvimento (inclui pytest e ruff)
pip install -r requirements-dev.txt
```

## Configurando o .env
```bash
cp .env.example .env
```
Após criar o .env, editar as variáveis e principalmente **SECRET_KEY**



---

## Banco de dados

```bash
# Apagar o banco
rm veiculos.db

# Rodar o seed (cria as tabelas + insere usuários e veículos)
python -m app.db.seed

# Rodar só o seed de usuários
python -m app.db.seeders.usuarios

# Rodar só o seed de veículos (requer cotação do dólar / Redis)
python -m app.db.seeders.veiculos
```

---

## Servidor

```bash
# Subir a API em modo desenvolvimento (reload automático)
uvicorn app.main:app --reload

# Subir em porta diferente
uvicorn app.main:app --reload --port 8001
```

---

## Swagger/OpenAPI - Documentação Interativa

Após a subida do servidor acessar: http://localhost:8000/docs

Isso dará acesso a documentação interativa

---

## Credenciais do seeder

Tabela de usuários cadastrado no seeder para testes.

  | username | password  | role  |
  |----------|-----------|-------|                                                                                                                                                                                                           
  | admin    | admin123  | ADMIN |
  | user     | user123   | USER  |  

---

## Testes

```bash
# Rodar todos os testes
pytest

# Com cobertura
pytest --cov=app

# Cobertura com relatório no terminal
pytest --cov=app --cov-report=term-missing

# Rodar um arquivo específico
pytest tests/integration/test_veiculos.py

# Rodar um teste específico
pytest tests/integration/test_veiculos.py::test_cadastro_veiculo_sucesso_admin
```

---

## Qualidade de código

```bash
# Verificar problemas
ruff check .

# Corrigir automaticamente o que for possível
ruff check . --fix

# Verificar formatação
ruff format --check .

# Formatar o código
ruff format .
```

