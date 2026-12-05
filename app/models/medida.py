from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, ForeignKeyConstraint, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

# Importa as classes apenas para o type checker (evita importação circular)
if TYPE_CHECKING:
    from app.models.ocorrencia import OcorrenciaAluno
    from app.models.utilizador import Utilizador


class Medida(Base):
    __tablename__ = "medida"
    __table_args__ = (
        ForeignKeyConstraint(
            ["ocorrencia_id", "aluno_id"],
            ["ocorrencia_aluno.ocorrencia_id", "ocorrencia_aluno.aluno_id"]
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    ocorrencia_id: Mapped[int] = mapped_column()
    aluno_id: Mapped[int] = mapped_column()
    tipo: Mapped[str] = mapped_column(String(50))
    descricao: Mapped[str] = mapped_column(Text)
    decidida_por: Mapped[int] = mapped_column(ForeignKey("utilizador.id"))
    data_aplicacao: Mapped[date] = mapped_column(Date, default=date.today)
    estado: Mapped[str] = mapped_column(String(20), default="pendente")
    data_cumprimento: Mapped[date | None] = mapped_column(Date, nullable=True)

    # Relações
    decisor: Mapped["Utilizador"] = relationship()
    ocorrencia_aluno: Mapped["OcorrenciaAluno"] = relationship(back_populates="medidas")