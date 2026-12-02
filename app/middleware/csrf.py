import secrets

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

METODOS_SEGUROS = {"GET", "HEAD", "OPTIONS", "TRACE"}


class CSRFMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # 1. Garante que existe sempre um token CSRF na sessão do cookie
        if "csrf_token" not in request.session:
            request.session["csrf_token"] = secrets.token_hex(32)

        token_sessao = request.session["csrf_token"]

        # 2. Se for método inseguro (POST, PUT, DELETE, PATCH), valida o token
        if request.method not in METODOS_SEGUROS:
            token_enviado = request.headers.get("X-CSRF-Token")

            if not token_enviado:
                content_type = request.headers.get("content-type", "")
                if (
                    "application/x-www-form-urlencoded" in content_type
                    or "multipart/form-data" in content_type
                ):
                    form = await request.form()
                    token_enviado = form.get("csrf_token")

            # Valida o token com segurança contra timing attacks
            if not token_enviado or not secrets.compare_digest(token_sessao, token_enviado):
                return Response(
                    content="Token CSRF inválido ou ausente.",
                    status_code=403,
                    media_type="text/plain",
                )

        # 3. Executa a requisição normalmente
        response = await call_next(request)

        # 4. Injeta SEMPRE o token no cabeçalho de resposta (GET e POST)
        response.headers["X-CSRF-Token"] = token_sessao

        return response
