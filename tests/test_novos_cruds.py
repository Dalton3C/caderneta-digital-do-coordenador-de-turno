from datetime import date

from app.models import Aluno, Classe, Curso, Medida, Ocorrencia, OcorrenciaAluno, Turma, Turno


def criar_dados_base(db):
    t = Turno(nome="Manhã")
    c = Curso(nome="Informática")
    cl = Classe(designacao="10.ª")
    db.add_all([t, c, cl])
    db.commit()
    
    turma = Turma(nome="INF10A", ano_lectivo="2026/2027", turno_id=t.id, curso_id=c.id, classe_id=cl.id)
    db.add(turma)
    db.commit()
    
    aluno = Aluno(numero_processo="1", nome="Aluno Teste", data_nascimento=date(2008,1,1), turma_id=turma.id)
    db.add(aluno)
    db.commit()
    
    return turma.id, aluno.id

# --- Testes do Painel Admin ---
def test_admin_acede_ao_painel(client, login):
    login("admin")
    r = client.get("/admin/painel")
    assert r.status_code == 200
    assert "Painel de Administração" in r.text

def test_coordenador_nao_acede_ao_painel(client, login):
    login("coordenador")
    r = client.get("/admin/painel")
    assert r.status_code == 403

# --- Testes de Apagar Turma ---
def test_apagar_turma_vazia(client, login, db):
    turma_id, _ = criar_dados_base(db)
    aluno = db.get(Aluno, 1)
    db.delete(aluno)
    db.commit()

    login("admin")
    r = client.post(f"/turmas/{turma_id}/apagar")
    assert r.status_code == 303
    db.expire_all()
    assert db.get(Turma, turma_id) is None

def test_nao_apagar_turma_com_alunos(client, login, db):
    turma_id, _ = criar_dados_base(db)
    login("admin")
    r = client.post(f"/turmas/{turma_id}/apagar")
    assert r.status_code == 303
    db.expire_all()
    assert db.get(Turma, turma_id) is not None

# --- Testes de Estado do Aluno ---
def test_alternar_estado_aluno(client, login, db):
    _, aluno_id = criar_dados_base(db)
    login("coordenador")
    
    r = client.post(f"/alunos/{aluno_id}/alternar-estado")
    assert r.status_code == 303
    db.expire_all()
    aluno = db.get(Aluno, aluno_id)
    assert aluno.activo is False

# --- Testes de Editar e Apagar Ocorrência ---
def test_editar_ocorrencia(client, login, db):
    criar_dados_base(db) # O ruff fica feliz porque não estamos a guardar variáveis que não usamos
    login("coordenador")
    
    oc = Ocorrencia(local="Sala 1", tipo="leve", gravidade="leve", descricao="Antes", registada_por=1)
    db.add(oc)
    db.commit()
    
    r = client.post(f"/ocorrencias/{oc.id}/editar", data={
        "local": "Sala 2", "tipo": "grave", "gravidade": "grave", "descricao": "Depois"
    })
    assert r.status_code == 303
    
    db.refresh(oc)
    assert oc.local == "Sala 2"
    assert oc.descricao == "Depois"

def test_apagar_ocorrencia(client, login, db):
    criar_dados_base(db)
    login("admin")
    
    oc = Ocorrencia(local="Sala 1", tipo="leve", gravidade="leve", descricao="Teste", registada_por=1)
    db.add(oc)
    db.commit()
    oc_id = oc.id
    
    r = client.post(f"/ocorrencias/{oc_id}/apagar")
    assert r.status_code == 303
    
    db.expire_all() # <--- LIMPA A CACHE
    assert db.get(Ocorrencia, oc_id) is None

# --- Testes de Medidas ---
def test_alterar_estado_medida(client, login, db):
    _, aluno_id = criar_dados_base(db)
    login("coordenador")
    
    oc = Ocorrencia(local="Sala", tipo="leve", gravidade="leve", descricao="Teste", registada_por=1)
    db.add(oc)
    db.flush()
    db.add(OcorrenciaAluno(ocorrencia_id=oc.id, aluno_id=aluno_id))
    med = Medida(ocorrencia_id=oc.id, aluno_id=aluno_id, tipo="Advertência", descricao="Teste", decidida_por=1)
    db.add(med)
    db.commit()
    
    r = client.post(f"/ocorrencias/{oc.id}/medidas/{med.id}/estado", data={"estado": "cumprida"})
    assert r.status_code == 303
    db.expire_all()
    db.refresh(med)
    assert med.estado == "cumprida"

def test_apagar_medida(client, login, db):
    _, aluno_id = criar_dados_base(db)
    login("admin")
    
    oc = Ocorrencia(local="Sala", tipo="leve", gravidade="leve", descricao="Teste", registada_por=1)
    db.add(oc)
    db.flush()
    db.add(OcorrenciaAluno(ocorrencia_id=oc.id, aluno_id=aluno_id))
    med = Medida(ocorrencia_id=oc.id, aluno_id=aluno_id, tipo="Advertência", descricao="Teste", decidida_por=1)
    db.add(med)
    db.commit()
    med_id = med.id
    
    r = client.post(f"/ocorrencias/{oc.id}/medidas/{med_id}/apagar")
    assert r.status_code == 303
    
    db.expire_all() # <--- LIMPA A CACHE
    assert db.get(Medida, med_id) is None