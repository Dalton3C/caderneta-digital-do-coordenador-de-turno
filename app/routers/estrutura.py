import re
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.deps import require_role
from app.flash import flash
from app.models import Classe, Curso, Turma, Turno, Utilizador
from app.templating import templates

router = APIRouter(prefix="/turmas")
ANO_LECTIVO = re.compile(r"^(\d{4})/(\d{4})$")
TODOS = ("admin", "coordenador", "professor")


def como_int(valor: str):
    return int(valor) if valor.strip().isdigit() else None


def opcoes(db: Session):
    return {
        "turnos": [(t.id, t.nome) for t in db.scalars(select(Turno).order_by(Turno.nome))],
        "cursos": [(c.id, c.nome) for c in db.scalars(select(Curso).order_by(Curso.nome))],
        "classes": [(c.id, c.designacao) for c in db.scalars(select(Classe).order_by(Classe.designacao))],
    }


def validar(db: Session, nome: str, ano: str, turno_id, curso_id, classe_id) -> dict:
    erros = {}
    if not nome.strip():
        erros["nome"] = "Indique o nome da turma, por exemplo INF10A."
    m = ANO_LECTIVO.match(ano.strip())
    if not m or int(m.group(2)) != int(m.group(1)) + 1:
        erros["ano_lectivo"] = "Use o formato AAAA/AAAA com anos seguidos, por exemplo 2026/2027."
    for campo, modelo, valor in (("turno_id", Turno, turno_id), ("curso_id", Curso, curso_id),
                                 ("classe_id", Classe, classe_id)):
        if valor is None or db.get(modelo, valor) is None:
            erros[campo] = "Escolha uma opção da lista."
    return erros


@router.get("")
def listar(request: Request, db: Annotated[Session, Depends(get_db)], 
    user: Annotated[Utilizador, Depends(require_role(*TODOS))]):
    turmas = db.scalars(
        select(Turma).options(joinedload(Turma.turno), joinedload(Turma.curso), joinedload(Turma.classe))
        .order_by(Turma.ano_lectivo.desc(), Turma.nome)
    ).all()
    return templates.TemplateResponse(request, "turmas/lista.html",
                                      {"titulo": "Turmas", "turmas": turmas, "user": user})


@router.get("/nova")
def nova_form(
    request: Request, 
    db: Annotated[Session, Depends(get_db)], 
    user: Annotated[Utilizador, Depends(require_role("admin"))]
):
    return templates.TemplateResponse(request, "turmas/form.html",
                                      {"titulo": "Nova turma", "valores": {}, "erros": {}, **opcoes(db)})


@router.post("/nova")
def nova(
    request: Request, 
    db: Annotated[Session, Depends(get_db)], 
    user: Annotated[Utilizador, Depends(require_role("admin"))],
    nome: Annotated[str, Form()] = "",
    ano_lectivo: Annotated[str, Form()] = "",
    turno_id: Annotated[str, Form()] = "",
    curso_id: Annotated[str, Form()] = "",
    classe_id: Annotated[str, Form()] = "",
):
    ids = (como_int(turno_id), como_int(curso_id), como_int(classe_id))
    erros = validar(db, nome, ano_lectivo, *ids)
    if not erros and db.scalar(select(Turma).where(Turma.nome == nome.strip(), Turma.ano_lectivo == ano_lectivo.strip())):
        erros["nome"] = "Já existe uma turma com este nome neste ano lectivo. Escolha outro nome."
        
    if erros:
        valores = {"nome": nome, "ano_lectivo": ano_lectivo, "turno_id": ids[0], "curso_id": ids[1], "classe_id": ids[2]}
        return templates.TemplateResponse(request, "turmas/form.html",
                                          {"titulo": "Nova turma", "valores": valores, "erros": erros, **opcoes(db)},
                                          status_code=400)
        
    assert ids[0] is not None
    assert ids[1] is not None
    assert ids[2] is not None
    
    db.add(Turma(nome=nome.strip(), ano_lectivo=ano_lectivo.strip(),
                 turno_id=ids[0], curso_id=ids[1], classe_id=ids[2]))
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        flash(request, "erro", "Não foi possível guardar a turma. Tente novamente.")
        return RedirectResponse("/turmas/nova", status_code=303)
    flash(request, "sucesso", "Turma criada com sucesso.")
    return RedirectResponse("/turmas", status_code=303)

# --- Rotas de Detalhe e Edição de Turmas ---

@router.get("/{id}")
def detalhe_turma(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))],
):
    turma = db.scalar(
        select(Turma).options(
            joinedload(Turma.turno), joinedload(Turma.curso), joinedload(Turma.classe)
        ).where(Turma.id == id)
    )
    if not turma:
        raise HTTPException(status_code=404, detail="Turma não encontrada")
    
    # Vamos buscar os alunos desta turma
    from app.models import Aluno
    alunos = db.scalars(select(Aluno).where(Aluno.turma_id == id).order_by(Aluno.nome)).all()
    
    return templates.TemplateResponse(
        request, "turmas/detalhe.html", 
        {"turma": turma, "alunos": alunos, "titulo": f"Turma {turma.nome}", "user": user}
    )

@router.get("/{id}/editar")
def editar_turma_form(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin"))],
):
    turma = db.get(Turma, id)
    if not turma:
        raise HTTPException(status_code=404, detail="Turma não encontrada")
        
    valores = {
        "nome": turma.nome, "ano_lectivo": turma.ano_lectivo,
        "turno_id": turma.turno_id, "curso_id": turma.curso_id, "classe_id": turma.classe_id
    }
    return templates.TemplateResponse(
        request, "turmas/form.html",
        {"titulo": f"Editar Turma {turma.nome}", "valores": valores, "erros": {}, "form_action": f"/turmas/{id}/editar", **opcoes(db)}
    )

@router.post("/{id}/editar")
def editar_turma(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],       # <-- MOVIDO PARA CIMA
    user: Annotated[dict, Depends(require_role("admin"))], # <-- MOVIDO PARA CIMA
    nome: Annotated[str, Form()] = "",
    ano_lectivo: Annotated[str, Form()] = "",
    turno_id: Annotated[str, Form()] = "",
    curso_id: Annotated[str, Form()] = "",
    classe_id: Annotated[str, Form()] = "",
):
    turma = db.get(Turma, id)
    if not turma:
        raise HTTPException(status_code=404, detail="Turma não encontrada")

    ids = (como_int(turno_id), como_int(curso_id), como_int(classe_id))
    erros = validar(db, nome, ano_lectivo, *ids)
    
    if not erros and db.scalar(select(Turma).where(Turma.nome == nome.strip(), Turma.ano_lectivo == ano_lectivo.strip(), Turma.id != id)):
        erros["nome"] = "Já existe outra turma com este nome neste ano lectivo."

    if erros:
        valores = {"nome": nome, "ano_lectivo": ano_lectivo, "turno_id": ids[0], "curso_id": ids[1], "classe_id": ids[2]}
        return templates.TemplateResponse(
            request, "turmas/form.html",
            {"titulo": "Editar Turma", "valores": valores, "erros": erros, "form_action": f"/turmas/{id}/editar", **opcoes(db)},
            status_code=400
        )
        
    assert ids[0] is not None
    assert ids[1] is not None
    assert ids[2] is not None
        
    turma.nome = nome.strip()
    turma.ano_lectivo = ano_lectivo.strip()
    turma.turno_id = ids[0]
    turma.curso_id = ids[1]
    turma.classe_id = ids[2]
    db.commit()
    
    flash(request, "sucesso", "Turma atualizada com sucesso.")
    return RedirectResponse("/turmas", status_code=303)

@router.post("/{id}/apagar")
def apagar_turma(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin"))]
):
    turma = db.get(Turma, id)
    if not turma:
        raise HTTPException(status_code=404, detail="Turma não encontrada")
    
    try:
        db.delete(turma)
        db.commit()
        flash(request, "sucesso", "Turma apagada com sucesso.")
    except IntegrityError:
        db.rollback()
        # A FK protegeu a base de dados. Avisamos o utilizador.
        flash(request, "erro", "Não é possível apagar: esta turma tem alunos associados. Mova os alunos primeiro ou edite a turma.")
        
    return RedirectResponse("/turmas", status_code=303)