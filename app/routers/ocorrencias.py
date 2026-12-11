from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, joinedload, selectinload

from app.database import get_db
from app.deps import require_role
from app.flash import flash
from app.models import Aluno, Medida, Ocorrencia, OcorrenciaAluno
from app.templating import templates

router = APIRouter(prefix="/ocorrencias")

@router.get("/nova")
def nova_form(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))]
):
    alunos = db.scalars(select(Aluno).order_by(Aluno.nome)).all()
    return templates.TemplateResponse(
        request, 
        "ocorrencias/form.html", 
        {
            "alunos": alunos, 
            "titulo": "Nova Ocorrência", 
            "user": user, 
            "ocorrencia": None  # <-- ADICIONA ESTA LINHA
        }
    )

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

@router.get("")
def listar_ocorrencias(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))],
    q: str = "",
    gravidade: str = ""
):
    query = select(Ocorrencia).options(
        joinedload(Ocorrencia.autor),
        selectinload(Ocorrencia.alunos)
    ).order_by(Ocorrencia.data_hora.desc())

        
    if user["role"] == "professor":
        query = query.where(Ocorrencia.registada_por == user["id"])

    if q:
        query = query.where(or_(
            Ocorrencia.local.ilike(f"%{q}%"),
            Ocorrencia.descricao.ilike(f"%{q}%")
        ))
    if gravidade:
        query = query.where(Ocorrencia.gravidade == gravidade)

    ocorrencias = db.scalars(query).all()
    return templates.TemplateResponse(
        request, "ocorrencias/lista.html", 
        {"ocorrencias": ocorrencias, "q": q, "gravidade": gravidade, "titulo": "Ocorrências", "user": user}
    )

@router.get("/{id}")
def detalhe_ocorrencia(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador", "professor"))]
):
    ocorrencia = db.scalar(
        select(Ocorrencia)
        .options(joinedload(Ocorrencia.autor), selectinload(Ocorrencia.alunos).joinedload(OcorrenciaAluno.aluno))
        .where(Ocorrencia.id == id)
    )
    if not ocorrencia:
        raise HTTPException(status_code=404, detail="Ocorrência não encontrada")
        
    if user["role"] == "professor" and ocorrencia.registada_por != user["id"]:
        raise HTTPException(status_code=403, detail="Não tem permissão para ver esta ocorrência.")
    
    return templates.TemplateResponse(
        request, "ocorrencias/detalhe.html", 
        {"ocorrencia": ocorrencia, "titulo": f"Ocorrência #{id}", "user": user}
    )

@router.post("/{id}/medidas/nova")
def nova_medida(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))],
    aluno_id: Annotated[int, Form()],
    tipo: Annotated[str, Form()],
    descricao: Annotated[str, Form()],
    data_aplicacao: Annotated[str, Form()]
):
    ocorrencia = db.get(Ocorrencia, id)
    if not ocorrencia:
        raise HTTPException(status_code=404, detail="Ocorrência não encontrada")
        
    try:
        data_obj = datetime.strptime(data_aplicacao, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Data inválida")

    nova = Medida(
        ocorrencia_id=id,
        aluno_id=aluno_id,
        tipo=tipo,
        descricao=descricao,
        decidida_por=user["id"],
        data_aplicacao=data_obj
    )
    db.add(nova)
    db.commit()
    
    flash(request, "sucesso", "Medida registada com sucesso.")
    return RedirectResponse(f"/ocorrencias/{id}", status_code=303)

@router.post("/{id}/apagar")
def apagar_ocorrencia(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))]
):
    ocorrencia = db.get(Ocorrencia, id)
    if not ocorrencia:
        raise HTTPException(status_code=404, detail="Ocorrência não encontrada")
    
    # O cascade="all, delete-orphan" no modelo Ocorrencia tratará de apagar as medidas e ligações N:N
    db.delete(ocorrencia)
    db.commit()
    
    flash(request, "sucesso", "Ocorrência apagada com sucesso.")
    return RedirectResponse("/ocorrencias", status_code=303)

@router.get("/{id}/editar")
def editar_ocorrencia_form(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))]
):
    oc = db.get(Ocorrencia, id)
    if not oc:
        raise HTTPException(status_code=404, detail="Ocorrência não encontrada")
        
    # Vamos buscar os alunos para evitar erros no template (mesmo que não os mostremos na edição)
    alunos = db.scalars(select(Aluno).order_by(Aluno.nome)).all()
    
    return templates.TemplateResponse(
        request, "ocorrencias/form.html", 
        {"ocorrencia": oc, "alunos": alunos, "titulo": "Editar Ocorrência", "user": user}
    )

@router.post("/{id}/editar")
def editar_ocorrencia(
    request: Request,
    id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))],
    local: Annotated[str, Form()],
    tipo: Annotated[str, Form()],
    gravidade: Annotated[str, Form()],
    descricao: Annotated[str, Form()]
):
    oc = db.get(Ocorrencia, id)
    if not oc:
        raise HTTPException(status_code=404, detail="Ocorrência não encontrada")
        
    # Atualiza os campos
    oc.local = local
    oc.tipo = tipo
    oc.gravidade = gravidade
    oc.descricao = descricao
    db.commit()
    
    flash(request, "sucesso", "Ocorrência atualizada com sucesso.")
    return RedirectResponse(f"/ocorrencias/{id}", status_code=303)

@router.post("/{id}/medidas/{medida_id}/apagar")
def apagar_medida(
    request: Request,
    id: int,
    medida_id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))]
):
    medida = db.get(Medida, medida_id)
    if medida and medida.ocorrencia_id == id:
        db.delete(medida)
        db.commit()
        flash(request, "sucesso", "Medida apagada.")
    return RedirectResponse(f"/ocorrencias/{id}", status_code=303)

@router.post("/{id}/medidas/{medida_id}/estado")
def alterar_estado_medida(
    request: Request,
    id: int,
    medida_id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[dict, Depends(require_role("admin", "coordenador"))],
    estado: Annotated[str, Form()]
):
    medida = db.get(Medida, medida_id)
    if medida and medida.ocorrencia_id == id:
        medida.estado = estado
        db.commit()
        flash(request, "sucesso", "Estado da medida atualizado.")
    return RedirectResponse(f"/ocorrencias/{id}", status_code=303)