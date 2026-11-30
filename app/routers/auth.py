from typing import Annotated

from fastapi import APIRouter, Depends, Form, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Utilizador
from app.security import verify_password
from app.templating import templates

router = APIRouter(prefix="", tags=["auth"])

@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    # Se já tiver sessão iniciada, redireciona para a raiz
    if request.session.get("user"):
        return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)
    return templates.TemplateResponse(request=request, name="auth/login.html")


@router.post("/login", response_class=HTMLResponse)
def login(
    request: Request,
    email: Annotated[str, Form()],
    password: Annotated[str, Form()],
    db: Annotated[Session, Depends(get_db)],
):
    user = db.scalar(select(Utilizador).where(Utilizador.email == email.strip().lower()))
    
    # Segurança: mensagem neutra se o user não existir OU a senha estiver errada
    if not user or not user.activo or not verify_password(password, user.password_hash):
        return templates.TemplateResponse(
            request=request,
            name="auth/login.html",
            context={
                "erro": "E-mail ou palavra-passe incorretos.",
                "email": email,
            },
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    # Gravar dados essenciais na sessão (cookie assinado)
    request.session["user"] = {
                "id": user.id,
                "nome": user.nome,
                "email": user.email,
                "role": user.perfil,
        }

    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)


@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)
