import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models
from app.database import Base, get_db
from app.main import app
from app.models import Utilizador
from app.security import hash_password

SENHA = "Demo#2026"
HASH = hash_password(SENHA)  # uma só vez: o bcrypt é lento de propósito
EMAILS = {
    "admin": "admin@caderneta.example",
    "coordenador": "coordenador@caderneta.example",
    "professor": "professor@caderneta.example",
}


@pytest.fixture
def engine():
    # StaticPool: no SQLite em memória, todas as ligações têm de partilhar a mesma base
    e = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(e)
    with Session(e) as db:
        for perfil, email in EMAILS.items():
            db.add(Utilizador(nome=f"{perfil} teste", email=email, perfil=perfil, password_hash=HASH))
        db.add(Utilizador(nome="inactivo", email="off@caderneta.example", perfil="professor",
                          password_hash=HASH, activo=False))
        db.commit()
    return e


@pytest.fixture
def db(engine):
    with Session(engine) as sessao:
        yield sessao


@pytest.fixture
def client(engine):
    def override_get_db():
        with Session(engine) as sessao:
            yield sessao

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app, follow_redirects=False) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def login(client):
    def _login(perfil: str):
        r = client.post("/login", data={"email": EMAILS[perfil], "password": SENHA})
        assert r.status_code == 303, "o login de teste falhou; confirma os nomes dos campos"
        return client
    return _login