from sqlalchemy import select

from app.models import Classe, Curso, Turma, Turno


def semear(db):
    t, c, k = Turno(nome="Manhã"), Curso(nome="Informática"), Classe(designacao="10.ª")
    db.add_all([t, c, k])
    db.commit()
    return t.id, c.id, k.id


def dados(ids, nome="INF10A", ano="2026/2027"):
    return {"nome": nome, "ano_lectivo": ano, "turno_id": ids[0], "curso_id": ids[1], "classe_id": ids[2]}


def test_admin_cria_turma(client, login, db):
    ids = semear(db)
    login("admin")
    r = client.post("/turmas/nova", data=dados(ids))
    assert r.status_code == 303
    assert db.scalar(select(Turma).where(Turma.nome == "INF10A")) is not None


def test_turma_repetida_mostra_erro(client, login, db):
    ids = semear(db)
    login("admin")
    client.post("/turmas/nova", data=dados(ids))
    r = client.post("/turmas/nova", data=dados(ids))
    assert r.status_code == 400
    assert "Já existe uma turma" in r.text


def test_ano_lectivo_invalido(client, login, db):
    ids = semear(db)
    login("admin")
    r = client.post("/turmas/nova", data=dados(ids, ano="2026"))
    assert r.status_code == 400
    assert "AAAA/AAAA" in r.text


def test_opcao_inexistente_e_recusada(client, login, db):
    login("admin")
    r = client.post("/turmas/nova", data=dados((999, 999, 999)))
    assert r.status_code == 400
    assert "Escolha uma opção" in r.text


def test_professor_nao_cria_turma(client, login, db):
    ids = semear(db)
    login("professor")
    assert client.post("/turmas/nova", data=dados(ids)).status_code == 403


def test_anonimo_vai_para_login(client):
    r = client.get("/turmas")
    assert r.status_code == 303
    assert r.headers["location"] == "/login"


def test_professor_ve_a_lista(client, login):
    login("professor")
    assert client.get("/turmas").status_code == 200