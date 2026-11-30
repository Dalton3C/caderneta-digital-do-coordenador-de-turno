from fastapi import Request


def flash(request: Request, tipo: str, texto: str) -> None:
    request.session["flash"] = {"tipo": tipo, "texto": texto}  # tipo: "sucesso" ou "erro"


def pop_flash(request: Request):
    return request.session.pop("flash", None)