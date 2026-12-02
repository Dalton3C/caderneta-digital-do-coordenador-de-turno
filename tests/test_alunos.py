from datetime import date

from sqlalchemy import select

from app.models import Aluno, Classe, Curso, Turma, Turno


def preparar_dados(db):
    t = Turno(nome="Manhã")
    c = Curso(nome="Informática")
    cl = Classe(designacao="10.ª")
    db.add_all([t, c, cl])
    db.commit()
    turma = Turma(nome="INF10A", ano_lectivo="2026/2027", turno_id=t.id, curso_id=c.id, classe_id=cl.id)
    db.add(turma)
    db.commit()
    return turma.id

def dados_aluno(turma_id, num="2026001"):
    return {
        "numero_processo": num,
        "nome": "Aluno Teste",
        "data_nascimento": "2008-05-12",
        "genero": "M",
        "turma_id": turma_id
    }

def test_coordenador_cria_aluno(client, login, db):
    turma_id = preparar_dados(db)
    login("coordenador")
    r = client.post("/alunos/novo", data=dados_aluno(turma_id), follow_redirects=False)
    assert r.status_code == 303
    assert db.scalar(select(Aluno).where(Aluno.numero_processo == "2026001")) is not None

def test_numero_processo_repetido_mostra_erro(client, login, db):
    turma_id = preparar_dados(db)
    login("coordenador")
    client.post("/alunos/novo", data=dados_aluno(turma_id))
    r = client.post("/alunos/novo", data=dados_aluno(turma_id))
    assert r.status_code == 400
    assert "já existe" in r.text

def test_professor_nao_pode_criar_aluno(client, login, db):
    turma_id = preparar_dados(db)
    login("professor")
    r = client.post("/alunos/novo", data=dados_aluno(turma_id))
    assert r.status_code == 403

def test_pesquisa_aluno(client, login, db):
    turma_id = preparar_dados(db)
    db.add(Aluno(numero_processo="123", nome="João Silva", data_nascimento=date(2008,1,1), turma_id=turma_id))
    db.commit()
    login("professor")
    r = client.get("/alunos?q=João")
    assert r.status_code == 200
    assert "João Silva" in r.text