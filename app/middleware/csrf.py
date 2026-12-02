import secrets
from typing import Any

from starlette.requests import Request
from starlette.responses import Response
from starlette.types import ASGIApp, Message, Receive, Scope, Send

METODOS_SEGUROS = {"GET", "HEAD", "OPTIONS", "TRACE"}


class CSRFMiddleware:
    def __init__(self, app: ASGIApp):
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive)

        # 1. Garante que existe sempre um token CSRF na sessão
        if "csrf_token" not in request.session:
            request.session["csrf_token"] = secrets.token_hex(32)
        
        token_sessao = request.session["csrf_token"]
        receive_to_pass = receive

        # 2. Se for método inseguro, valida o token
        if request.method not in METODOS_SEGUROS:
            token_enviado = request.headers.get("X-CSRF-Token")

            if not token_enviado:
                body = await request.body()
                
                # Cria um "replay" do body usando o tipo Message correto
                async def receive_replay() -> Message:
                    return {"type": "http.request", "body": body, "more_body": False}
                
                receive_to_pass = receive_replay
                temp_request = Request(scope, receive_replay)
                
                content_type = request.headers.get("content-type", "")
                if "application/x-www-form-urlencoded" in content_type or "multipart/form-data" in content_type:
                    form = await temp_request.form()
                    token_from_form = form.get("csrf_token")
                    if isinstance(token_from_form, str):
                        token_enviado = token_from_form

            if not isinstance(token_enviado, str) or not secrets.compare_digest(token_sessao, token_enviado):
                response = Response("Token CSRF inválido ou ausente.", status_code=403)
                await response(scope, receive, send)
                return

        # 3. Intercepta a resposta para injetar o token no cabeçalho
        async def send_wrapper(message: Message) -> None:
            if message["type"] == "http.response.start":
                headers = message.get("headers", [])
                # Filtra para garantir que não há duplicados
                headers = [(k, v) for k, v in headers if k.lower() != b"x-csrf-token"]
                headers.append((b"x-csrf-token", token_sessao.encode()))
                message["headers"] = headers
            await send(message)

        # 4. Executa a requisição normalmente
        await self.app(scope, receive_to_pass, send_wrapper)