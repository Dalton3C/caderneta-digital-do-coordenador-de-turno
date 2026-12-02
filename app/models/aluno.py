from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.estrutura import Turma


class Aluno(Base):
    __tablename__ = "aluno"

    id: Mapped[int] = mapped_column(primary_key=True)
    numero_processo: Mapped[str] = mapped_column(String(20), unique=True, index=True)
    nome: Mapped[str] = mapped_column(String(120))
    data_nascimento: Mapped[date] = mapped_column(Date)
    genero: Mapped[str | None] = mapped_column(String(20), nullable=True)  # M, F ou Outro
    turma_id: Mapped[int] = mapped_column(ForeignKey("turma.id"))
    activo: Mapped[bool] = mapped_column(Boolean, default=True)

    turma: Mapped["Turma"] = relationship()