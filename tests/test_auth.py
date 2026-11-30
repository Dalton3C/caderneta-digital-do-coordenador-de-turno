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


@pytest.fixture
def client():
    # StaticPool: com SQLite em memória, todas as ligações têm de partilhar a mesma base
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        db.add(Utilizador(nome="Coordenador Teste", email="coord@caderneta.example",
                          perfil="coordenador", password_hash=hash_password(SENHA)))
        db.add(Utilizador(nome="Inactivo Teste", email="off@caderneta.example", perfil="professor",
                          password_hash=hash_password(SENHA), activo=False))
        db.commit()

    def override_get_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app, follow_redirects=False) as c:
        yield c
    app.dependency_overrides.clear()


def entrar(client, email, senha):
    return client.post("/login", data={"email": email, "password": senha})


def test_login_valido_cria_sessao_e_redirecciona(client):
    r = entrar(client, "coord@caderneta.example", SENHA)
    assert r.status_code == 303
    assert "session" in client.cookies


def test_palavra_passe_errada_mostra_erro_e_nao_cria_sessao(client):
    r = entrar(client, "coord@caderneta.example", "errada")
    assert r.status_code == 401
    assert "session" not in client.cookies


def test_email_inexistente_tem_a_mesma_resposta(client):
    r = entrar(client, "ninguem@caderneta.example", SENHA)
    assert r.status_code == 401


def test_utilizador_inactivo_nao_entra(client):
    r = entrar(client, "off@caderneta.example", SENHA)
    assert r.status_code == 401


def test_logout_redirecciona_para_login(client):
    entrar(client, "coord@caderneta.example", SENHA)
    r = client.post("/logout")
    assert r.status_code == 303
    assert r.headers["location"] == "/login"
    