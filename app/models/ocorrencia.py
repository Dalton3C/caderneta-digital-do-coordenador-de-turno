from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.aluno import Aluno
from app.models.utilizador import Utilizador

if TYPE_CHECKING:
    from app.models.medida import Medida

class Ocorrencia(Base):
    __tablename__ = "ocorrencia"

    id: Mapped[int] = mapped_column(primary_key=True)
    data_hora: Mapped[datetime] = mapped_column(DateTime, default=func.now())
    local: Mapped[str] = mapped_column(String(120))
    tipo: Mapped[str] = mapped_column(String(30))
    gravidade: Mapped[str] = mapped_column(String(15))
    descricao: Mapped[str] = mapped_column(Text)
    estado: Mapped[str] = mapped_column(String(20), default="aberta")
    registada_por: Mapped[int] = mapped_column(ForeignKey("utilizador.id"))

    autor: Mapped["Utilizador"] = relationship()
    alunos: Mapped[list["OcorrenciaAluno"]] = relationship(back_populates="ocorrencia", cascade="all, delete-orphan")

class OcorrenciaAluno(Base):
    __tablename__ = "ocorrencia_aluno"

    ocorrencia_id: Mapped[int] = mapped_column(ForeignKey("ocorrencia.id"), primary_key=True)
    aluno_id: Mapped[int] = mapped_column(ForeignKey("aluno.id"), primary_key=True)
    papel: Mapped[str] = mapped_column(String(20), default="envolvido")
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    ocorrencia: Mapped["Ocorrencia"] = relationship(back_populates="alunos")
    aluno: Mapped["Aluno"] = relationship()
    medidas: Mapped[list["Medida"]] = relationship(back_populates="ocorrencia_aluno", cascade="all, delete-orphan")