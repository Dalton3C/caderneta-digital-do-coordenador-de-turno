import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.models import Classe, Curso, Turma, Turno
from scripts.seed import semear_estrutura


def test_sqlite_aplica_chaves_estrangeiras(db):
    db.add(Turma(nome="X1", ano_lectivo="2026/2027", turno_id=999, curso_id=999, classe_id=999))
    with pytest.raises(IntegrityError):
        db.commit()


def test_turma_repetida_no_mesmo_ano_e_recusada(db):
    t, c, k = Turno(nome="Manhã"), Curso(nome="Informática"), Classe(designacao="10.ª")
    db.add_all([t, c, k])
    db.commit()
    db.add(Turma(nome="INF10A", ano_lectivo="2026/2027", turno_id=t.id, curso_id=c.id, classe_id=k.id))
    db.commit()
    db.add(Turma(nome="INF10A", ano_lectivo="2026/2027", turno_id=t.id, curso_id=c.id, classe_id=k.id))
    with pytest.raises(IntegrityError):
        db.commit()


def test_seed_da_estrutura_e_idempotente(db):
    semear_estrutura(db)
    db.commit()
    primeira = len(db.scalars(select(Turma)).all())
    semear_estrutura(db)
    db.commit()
    assert primeira > 0
    assert len(db.scalars(select(Turma)).all()) == primeira