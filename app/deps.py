from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Utilizador

def get_current_user(request: Request, db: Session = Depends(get_db)):
    user_id = request.session.get("user", {}).get("id")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_303_SEE_OTHER, headers={"Location": "/login"})
    user = db.get(Utilizador, user_id)
    if not user or not user.activo:
        raise HTTPException(status_code=status.HTTP_303_SEE_OTHER, headers={"Location": "/login"})
    return user

def require_role(*perfis: str):
    def verificar(user: Utilizador = Depends(get_current_user)):
        if user.perfil not in perfis:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Não tem permissão para aceder a esta página.")
        return user
    return verificar