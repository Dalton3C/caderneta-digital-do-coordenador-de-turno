import bcrypt
from fastapi import APIRouter, Form, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse

from app.templating import templates

router = APIRouter(prefix="", tags=["auth"])

# NOTA: Quando integrarem com a BD (SQLAlchemy), substituam este dicionário
# por uma consulta real à tabela de Utilizadores.
# Senha de teste em bcrypt para "senha123":
MOCK_USERS = {
    "admin@escola.pt": {
        "id": 1,
        "nome": "Diretor Dalto",
        "email": "admin@escola.pt",
        "hashed_password": bcrypt.hashpw(b"senha123", bcrypt.gensalt()).decode("utf-8"),
        "role": "admin",
    }
}


def verificar_palavra_passe(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8"),
    )


@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    # Se já tiver sessão iniciada, redireciona para a raiz
    if request.session.get("user"):
        return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)
    return templates.TemplateResponse(request=request, name="auth/login.html")


@router.post("/login", response_class=HTMLResponse)
def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
):
    user = MOCK_USERS.get(email.strip().lower())

    # Segurança: mensagem neutra se o user não existir OU a senha estiver errada
    if not user or not verificar_palavra_passe(password, user["hashed_password"]):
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
        "id": user["id"],
        "nome": user["nome"],
        "email": user["email"],
        "role": user["role"],
    }

    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)


@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=status.HTTP_302_FOUND)
