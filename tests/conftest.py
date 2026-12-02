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


# --- Cliente de Testes Inteligente com CSRF ---
class CSRFTestClient(TestClient):
    """TestClient que anexa automaticamente o token CSRF a pedidos POST/PUT/DELETE."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._csrf_token = None

    def request(self, method: str, url, **kwargs):
        method_up = method.upper()

        # Garante que headers é SEMPRE um dicionário real e nunca None
        headers = kwargs.get("headers")
        if headers is None:
            headers = {}
            kwargs["headers"] = headers
        elif not isinstance(headers, dict):
            headers = dict(headers)
            kwargs["headers"] = headers

        data = kwargs.get("data")

        if method_up not in {"GET", "HEAD", "OPTIONS", "TRACE"}:
            tem_token = "X-CSRF-Token" in headers or (isinstance(data, dict) and "csrf_token" in data)

            if not tem_token:
                # Se ainda não temos o token em memória, faz um GET rápido para obter da sessão
                if not self._csrf_token:
                    res = self.get("/health")
                    self._csrf_token = res.headers.get("X-CSRF-Token")

                if self._csrf_token:
                    headers["X-CSRF-Token"] = self._csrf_token

        response = super().request(method, url, **kwargs)

        # Mantém o token atualizado caso o servidor tenha gerado um novo
        if "X-CSRF-Token" in response.headers:
            self._csrf_token = response.headers["X-CSRF-Token"]

        return response


@pytest.fixture
def client(engine):
    def override_get_db():
        with Session(engine) as sessao:
            yield sessao

    app.dependency_overrides[get_db] = override_get_db
    with CSRFTestClient(app, follow_redirects=False) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def login(client):
    def _login(role="admin"):
        # Autentica usando as constantes oficiais definidas no topo (SENHA e EMAILS)
        return client.post(
            "/login",
            data={
                "email": EMAILS[role],
                "password": SENHA,
            },
        )
    return _login