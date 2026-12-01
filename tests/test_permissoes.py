def test_sem_sessao_redirecciona_para_login(client):
    r = client.get("/admin/painel")
    assert r.status_code == 303
    assert r.headers["location"] == "/login"


def test_professor_recebe_a_pagina_403(client, login):
    login("professor")
    r = client.get("/admin/painel")
    assert r.status_code == 403
    assert "Acesso Proibido" in r.text


def test_coordenador_recebe_403(client, login):
    login("coordenador")
    assert client.get("/admin/painel").status_code == 403


def test_admin_acede_ao_painel(client, login):
    login("admin")
    assert client.get("/admin/painel").status_code == 200