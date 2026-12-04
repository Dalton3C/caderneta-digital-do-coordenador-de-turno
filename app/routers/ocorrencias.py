from typing import Annotated

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import require_role
from app.flash import flash
from app.models import Aluno, Ocorrencia, OcorrenciaAluno
from app.templating import templates

router = APIRouter(prefix="/ocorrencias")

@router.get("/nova")
def nova_form(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))]
):
    alunos = db.scalars(select(Aluno).order_by(Aluno.nome)).all()
    return templates.TemplateResponse(request, "ocorrencias/form.html", {"alunos": alunos, "titulo": "Nova Ocorrência", "user": user})

@router.post("/nova")
def nova(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))],
    local: Annotated[str, Form()],
    tipo: Annotated[str, Form()],
    gravidade: Annotated[str, Form()],
    descricao: Annotated[str, Form()],
    alunos_ids: Annotated[list[int], Form()]
):
    nova_ocorrencia = Ocorrencia(
        local=local, tipo=tipo, gravidade=gravidade, descricao=descricao,
        registada_por=user["id"]
    )
    db.add(nova_ocorrencia)
    db.flush() # Para obter o ID antes do commit

    for aluno_id in alunos_ids:
        db.add(OcorrenciaAluno(ocorrencia_id=nova_ocorrencia.id, aluno_id=aluno_id))

    db.commit()
    flash(request, "sucesso", "Ocorrência registada com sucesso.")
    return RedirectResponse("/ocorrencias/nova", status_code=303)