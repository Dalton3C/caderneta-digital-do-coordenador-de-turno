from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.config import settings
from app.routers import auth, estrutura
from app.templating import templates

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Caderneta Digital")

# Ativa a sessão por cookie assinado
app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)

# Ficheiros estáticos
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# Registar rotas
app.include_router(auth.router)
app.include_router(estrutura.router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    user = request.session.get("user")
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"titulo": "Caderneta Digital", "user": user},
    )