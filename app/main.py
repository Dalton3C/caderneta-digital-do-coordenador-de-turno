from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.config import settings
from app.deps import require_role
from app.middleware.csrf import CSRFMiddleware
from app.routers import alunos, auth, estrutura, ocorrencias
from app.templating import templates

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Caderneta Digital")

# Middleware de Sessão
app.add_middleware(CSRFMiddleware)
app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)
# Estáticos
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# Routers
app.include_router(auth.router)
app.include_router(estrutura.router)
app.include_router(alunos.router)
app.include_router(ocorrencias.router)


# --- Tratamento de Erros de Permissão ---
@app.exception_handler(status.HTTP_401_UNAUTHORIZED)
async def unauthorized_handler(request: Request, exc: HTTPException):
    """Redireciona para o login se tentar aceder a rota protegida sem sessão."""
    return RedirectResponse(url="/login", status_code=status.HTTP_303_SEE_OTHER)


@app.exception_handler(status.HTTP_403_FORBIDDEN)
async def forbidden_handler(request: Request, exc: HTTPException):
    return templates.TemplateResponse(
        request=request,
        name="403.html",
        context={"titulo": "Acesso Proibido", "detail": exc.detail},  
        status_code=status.HTTP_403_FORBIDDEN,
    )


# --- Rotas Base ---
@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    user = request.session.get("user")
    return templates.TemplateResponse(
        request=request,
        name="index.html",  # <--- ALTERA AQUI PARA index.html
        context={"titulo": "Caderneta Digital", "user": user},
    )

# Rota protegida exclusiva para Administradores
# Criar a dependência fora da função (evita a chamada repetida)
exigir_admin = require_role("admin")


# Rota protegida exclusiva para Administradores
@app.get("/admin/painel", response_class=HTMLResponse)
def painel_admin(request: Request, user: Annotated[dict, Depends(exigir_admin)]):
    return templates.TemplateResponse(
        request=request,
        name="base.html",
        context={"titulo": f"Painel de Administração - Bem-vindo {user.get('nome', '')}"},
    )