from collections.abc import Callable

from fastapi import HTTPException, Request, status


def get_current_user(request: Request) -> dict | None:
    """Recupera o utilizador autenticado da sessão (cookie assinado)."""
    return request.session.get("user")


def require_role(*allowed_roles: str) -> Callable:
    """Verifica se o utilizador está autenticado e se pertence a um dos perfis autorizados."""

    def role_checker(request: Request) -> dict:
        user = get_current_user(request)

        # 1. Se não tiver sessão iniciada -> 401 (Não autenticado)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Sessão não iniciada. Por favor, inicie sessão.",
            )

        # 2. Se o perfil não estiver na lista permitida -> 403 (Proibido)
        user_role = user.get("perfil") or user.get("role")
        if user_role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Não tem permissão para aceder a este recurso.",
            )

        return user

    return role_checker