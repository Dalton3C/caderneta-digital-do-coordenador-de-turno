from datetime import date

from sqlalchemy import select

from app.models import Aluno, Classe, Curso, Ocorrencia, OcorrenciaAluno, Turma, Turno


def preparar_alunos(db):
    t = Turno(nome="Manhã")
    c = Curso(nome="Informática")
    cl = Classe(designacao="10.ª")
    db.add_all([t, c, cl])
    db.commit()
    turma = Turma(nome="INF10A", ano_lectivo="2026/2027", turno_id=t.id, curso_id=c.id, classe_id=cl.id)
    db.add(turma)
    db.commit()
    a1 = Aluno(numero_processo="1", nome="Aluno 1", data_nascimento=date(2008,1,1), turma_id=turma.id)
    a2 = Aluno(numero_processo="2", nome="Aluno 2", data_nascimento=date(2008,1,1), turma_id=turma.id)
    db.add_all([a1, a2])
    db.commit()
    return a1.id, a2.id

def test_registar_ocorrencia_multiplos_alunos(client, login, db):
    a1_id, a2_id = preparar_alunos(db)
    login("coordenador")
    
    # Nota: O TestClient não envia listas múltiplas da mesma forma que um form HTML,
    # por isso enviamos a lista diretamente no data.
    r = client.post("/ocorrencias/nova", data={
        "local": "Pátio",
        "tipo": "disciplinar",
        "gravidade": "leve",
        "descricao": "Discussão",
        "alunos_ids": [a1_id, a2_id]
    })
    assert r.status_code == 303
    
    ocorrencia = db.scalar(select(Ocorrencia))
    assert ocorrencia is not None
    assert ocorrencia.local == "Pátio"
    
    ligacoes = db.scalars(select(OcorrenciaAluno).where(OcorrenciaAluno.ocorrencia_id == ocorrencia.id)).all()
    assert len(ligacoes) == 2