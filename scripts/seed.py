from datetime import date

from sqlalchemy import select

from app.database import SessionLocal
from app.models import (
    Aluno,
    Classe,
    Curso,
    Medida,
    Ocorrencia,
    OcorrenciaAluno,
    Turma,
    Turno,
    Utilizador,
)
from app.security import hash_password

# Dados FICTÍCIOS, só para desenvolvimento e demonstração local.
SENHA_DEMO = "Demo#2026"
UTILIZADORES = [
    ("Administrador Demo", "admin@caderneta.example", "admin"),
    ("Coordenador Demo", "coordenador@caderneta.example", "coordenador"),
    ("Professor Demo", "professor@caderneta.example", "professor"),
]

TURNOS = ["Manhã", "Tarde", "Noite"]
CLASSES = ["10.ª", "11.ª", "12.ª", "13.ª"]
CURSOS = ["Informática", "Electricidade", "Mecânica", "Construção Civil"]
TURMAS = [("INF10A", "2026/2027", "Manhã", "Informática", "10.ª"),
          ("INF11A", "2026/2027", "Tarde", "Informática", "11.ª"),
          ("ELE10A", "2026/2027", "Manhã", "Electricidade", "10.ª")]

def obter_ou_criar(db, modelo, campo, valor):
    obj = db.scalar(select(modelo).where(getattr(modelo, campo) == valor))
    if obj is None:
        obj = modelo(**{campo: valor})
        db.add(obj)
        db.flush()
    return obj


def semear_estrutura(db):
    turnos = {n: obter_ou_criar(db, Turno, "nome", n) for n in TURNOS}
    classes = {n: obter_ou_criar(db, Classe, "designacao", n) for n in CLASSES}
    cursos = {n: obter_ou_criar(db, Curso, "nome", n) for n in CURSOS}
    for nome, ano, turno, curso, classe in TURMAS:
        if not db.scalar(select(Turma).where(Turma.nome == nome, Turma.ano_lectivo == ano)):
            db.add(Turma(nome=nome, ano_lectivo=ano, turno=turnos[turno], curso=cursos[curso], classe=classes[classe]))
    db.flush()

def semear_alunos(db):
    # Procura a primeira turma criada (ex: INF10A)
    turma = db.query(Turma).first()
    if not turma:
        print("Nenhuma turma encontrada. Cria turmas primeiro.")
        return

    ALUNOS = [
        ("2026001", "João Silva", date(2008, 5, 12), "M"),
        ("2026002", "Maria Santos", date(2008, 8, 20), "F"),
        ("2026003", "Carlos Alberto", date(2007, 3, 5), "M"),
        ("2026004", "Ana Rita", date(2008, 11, 30), "F"),
        ("2026005", "Pedro Miguel", date(2008, 1, 15), "M"),
    ]

    for num, nome, data_nasc, genero in ALUNOS:
        if not db.query(Aluno).filter_by(numero_processo=num).first():
            db.add(Aluno(
                numero_processo=num,
                nome=nome,
                data_nascimento=data_nasc,
                genero=genero,
                turma_id=turma.id
            ))

def semear_ocorrencias(db):
    # Procura o admin e os alunos
    admin = db.query(Utilizador).filter_by(perfil="admin").first()
    alunos = db.query(Aluno).limit(3).all()
    if not admin or not alunos:
        return

    # Ocorrência 1 (Já com medida)
    if not db.query(Ocorrencia).filter_by(local="Pátio Principal").first():
        oc1 = Ocorrencia(
            local="Pátio Principal", tipo="disciplinar", gravidade="grave",
            descricao="Discussão acesa entre alunos durante o intervalo.", registada_por=admin.id
        )
        db.add(oc1)
        db.flush()

        # Associar os 2 primeiros alunos
        db.add(OcorrenciaAluno(ocorrencia_id=oc1.id, aluno_id=alunos[0].id, papel="autor"))
        db.add(OcorrenciaAluno(ocorrencia_id=oc1.id, aluno_id=alunos[1].id, papel="vitima"))
        db.flush()

        # Adicionar uma medida ao aluno 1
        db.add(Medida(
            ocorrencia_id=oc1.id, aluno_id=alunos[0].id, tipo="Advertência Escrita",
            descricao="Aluno advertido formalmente.", decidida_por=admin.id, data_aplicacao=date.today()
        ))

    # Ocorrência 2 (Sem medida ainda)
    if not db.query(Ocorrencia).filter_by(local="Sala 12").first():
        oc2 = Ocorrencia(
            local="Sala 12", tipo="pedagogico", gravidade="leve",
            descricao="Aluno recorrentemente sem material.", registada_por=admin.id
        )
        db.add(oc2)
        db.flush()
        db.add(OcorrenciaAluno(ocorrencia_id=oc2.id, aluno_id=alunos[2].id, papel="envolvido"))

def main() -> None:
    with SessionLocal() as db:
        for nome, email, perfil in UTILIZADORES:
            if db.scalar(select(Utilizador).where(Utilizador.email == email)):
                continue
            db.add(Utilizador(nome=nome, email=email, perfil=perfil,
                              password_hash=hash_password(SENHA_DEMO)))
        semear_estrutura(db)
        semear_alunos(db)
        semear_ocorrencias(db)
        db.commit()
        print(f"Utilizadores na base de dados: {len(db.scalars(select(Utilizador)).all())}")


if __name__ == "__main__":
    main()