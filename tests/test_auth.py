from tests.conftest import EMAILS, SENHA


def test_login_valido_redirecciona_e_cria_sessao(client):
    r = client.post("/login", data={"email": EMAILS["coordenador"], "password": SENHA})
    assert r.status_code == 303
    assert "session" in client.cookies


def test_palavra_passe_errada_nao_cria_sessao(client):
    r = client.post("/login", data={"email": EMAILS["coordenador"], "password": "errada"})
    assert r.status_code == 401
    # Com o CSRF ativo, o cookie de sessão guarda o token CSRF anónimo.
    # Provamos que o utilizador NÃO ficou autenticado tentando aceder a uma rota protegida:
    assert client.get("/admin/painel").status_code == 303


def test_email_inexistente_tem_a_mesma_resposta(client):
    r = client.post("/login", data={"email": "ninguem@caderneta.example", "password": SENHA})
    assert r.status_code == 401


def test_utilizador_inactivo_nao_entra(client):
    r = client.post("/login", data={"email": "off@caderneta.example", "password": SENHA})
    assert r.status_code == 401


def test_logout_redirecciona_para_login(client, login):
    login("coordenador")
    r = client.post("/logout")
    assert r.status_code == 303
    assert r.headers["location"] == "/login"