from datetime import date

from sqlalchemy import select

from app.models import Aluno, Classe, Curso, Medida, Ocorrencia, OcorrenciaAluno, Turma, Turno


def preparar_ocorrencia(db):
    t = Turno(nome="Manhã")
    c = Curso(nome="Informática")
    cl = Classe(designacao="10.ª")
    db.add_all([t, c, cl])
    db.commit()
    turma = Turma(nome="INF10A", ano_lectivo="2026/2027", turno_id=t.id, curso_id=c.id, classe_id=cl.id)
    db.add(turma)
    db.commit()
    a1 = Aluno(numero_processo="1", nome="Aluno 1", data_nascimento=date(2008,1,1), turma_id=turma.id)
    db.add(a1)
    db.commit()
    
    oc = Ocorrencia(local="Sala", tipo="disciplinar", gravidade="leve", descricao="Teste", registada_por=1)
    db.add(oc)
    db.flush()
    
    lig = OcorrenciaAluno(ocorrencia_id=oc.id, aluno_id=a1.id)
    db.add(lig)
    db.commit()
    
    return oc.id, a1.id

def test_coordenador_aplica_medida(client, login, db):
    oc_id, a1_id = preparar_ocorrencia(db)
    login("coordenador")
    
    r = client.post(f"/ocorrencias/{oc_id}/medidas/nova", data={
        "aluno_id": a1_id,
        "tipo": "Advertência Verbal",
        "descricao": "Aluno advertido.",
        "data_aplicacao": "2026-12-05"
    })
    assert r.status_code == 303
    
    medida = db.scalar(select(Medida))
    assert medida is not None
    assert medida.tipo == "Advertência Verbal"
    assert medida.estado == "pendente"

def test_professor_nao_pode_aplicar_medida(client, login, db):
    oc_id, a1_id = preparar_ocorrencia(db)
    login("professor")
    
    r = client.post(f"/ocorrencias/{oc_id}/medidas/nova", data={
        "aluno_id": a1_id, "tipo": "Suspensão", "descricao": "Teste", "data_aplicacao": "2026-12-05"
    })
    assert r.status_code == 403