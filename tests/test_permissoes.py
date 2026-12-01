import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from app.deps import require_role
from app.main import app

client = TestClient(app)


class MockRequest:
    def __init__(self, user=None):
        self.session = {"user": user} if user else {}


def test_sem_autenticacao_lanca_401():
    checker = require_role("admin")
    request = MockRequest(user=None)
    with pytest.raises(HTTPException) as exc_info:
        checker(request)
    assert exc_info.value.status_code == 401


def test_perfil_invalido_lanca_403():
    checker = require_role("admin")
    request = MockRequest(user={"nome": "Prof", "role": "professor"})
    with pytest.raises(HTTPException) as exc_info:
        checker(request)
    assert exc_info.value.status_code == 403


def test_perfil_valido_autorizado():
    checker = require_role("admin", "coordenador")
    user = {"nome": "Dalton Admin", "role": "admin"}
    request = MockRequest(user=user)
    resultado = checker(request)
    assert resultado == user


def test_acesso_anonimo_ao_painel_redireciona_303():
    response = client.get("/admin/painel", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/login"