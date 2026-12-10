from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.database import get_db
from app.deps import require_role
from app.flash import flash
from app.models import Aluno, Ocorrencia, OcorrenciaAluno, Turma
from app.templating import templates

router = APIRouter(prefix="/alunos")

@router.get("")
def listar_alunos(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))],
    q: str = "",
    turma_id: int | None = None
):
    query = select(Aluno).options(joinedload(Aluno.turma)).order_by(Aluno.nome)

    if turma_id:
        query = query.where(Aluno.turma_id == turma_id)
        
    if q:
        query = query.where(or_(
            Aluno.nome.ilike(f"%{q}%"),
            Aluno.numero_processo.ilike(f"%{q}%")
        ))
    alunos = db.scalars(query).all()
    return templates.TemplateResponse(request, "alunos/lista.html", {"alunos": alunos, "q": q, "titulo": "Alunos", "user": user})

@router.get("/novo")
def novo_aluno_form(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))]
):
    turmas = db.scalars(select(Turma).order_by(Turma.nome)).all()
    return templates.TemplateResponse(request, "alunos/form.html", {"turmas": turmas, "titulo": "Novo Aluno", "user": user})

@router.post("/novo")
def novo_aluno(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))],
    numero_processo: Annotated[str, Form()],
    nome: Annotated[str, Form()],
    data_nascimento: Annotated[str, Form()],
    genero: Annotated[str, Form()],
    turma_id: Annotated[int, Form()]
):
    turmas = db.scalars(select(Turma).order_by(Turma.nome)).all()
    
    # 1. Validar a data (converter de string para date object)
    try:
        data_obj = datetime.strptime(data_nascimento, "%Y-%m-%d").date()
    except ValueError:
        return templates.TemplateResponse(
            request, "alunos/form.html", 
            {"turmas": turmas, "titulo": "Novo Aluno", "user": user, "erro": "Data de nascimento inválida."},
            status_code=400
        )

    # 2. Validar se o número de processo já existe
    if db.scalar(select(Aluno).where(Aluno.numero_processo == numero_processo)):
        return templates.TemplateResponse(
            request, "alunos/form.html", 
            {"turmas": turmas, "titulo": "Novo Aluno", "user": user, "erro": "Número de processo já existe."},
            status_code=400
        )

    # 3. Criar o aluno com o objeto date
    novo = Aluno(
        numero_processo=numero_processo,
        nome=nome,
        data_nascimento=data_obj,  # Usar o objeto date
        genero=genero,
        turma_id=turma_id
    )
    db.add(novo)
    db.commit()
    
    flash(request, "sucesso", "Aluno registado com sucesso.")
    return RedirectResponse("/alunos", status_code=303)

@router.get("/{id}")
def detalhe_aluno(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))],
):
    aluno = db.scalar(select(Aluno).options(joinedload(Aluno.turma)).where(Aluno.id == id))
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
        
    # Procurar todas as ocorrências onde este aluno está envolvido
    ocorrencias = db.scalars(
        select(OcorrenciaAluno)
        .options(
            joinedload(OcorrenciaAluno.ocorrencia).joinedload(Ocorrencia.autor),
            selectinload(OcorrenciaAluno.medidas)
        )
        .where(OcorrenciaAluno.aluno_id == id)
        .join(Ocorrencia, OcorrenciaAluno.ocorrencia_id == Ocorrencia.id)
        .order_by(Ocorrencia.data_hora.desc())
    ).all()

    return templates.TemplateResponse(
        request, "alunos/detalhe.html", 
        {"aluno": aluno, "ocorrencias": ocorrencias, "titulo": f"Perfil de {aluno.nome}", "user": user}
    )

@router.post("/{id}/alternar-estado")
def alternar_estado_aluno(
    request: Request, 
    id: int, 
    db: Annotated[Session, Depends(get_db)], 
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))]
):
    aluno = db.get(Aluno, id)
    if aluno:
        aluno.activo = not aluno.activo
        db.commit()
        estado = "ativado" if aluno.activo else "desativado"
        flash(request, "sucesso", f"Aluno {estado} com sucesso.")
    return RedirectResponse(f"/alunos/{id}", status_code=303) # Redireciona para o perfil dele