from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Turno(Base):
    __tablename__ = "turno"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(40), unique=True)


class Curso(Base):
    __tablename__ = "curso"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), unique=True)


class Classe(Base):
    __tablename__ = "classe"
    id: Mapped[int] = mapped_column(primary_key=True)
    designacao: Mapped[str] = mapped_column(String(20), unique=True)


class Turma(Base):
    __tablename__ = "turma"
    __table_args__ = (UniqueConstraint("nome", "ano_lectivo", name="uq_turma_nome_ano"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(40))
    ano_lectivo: Mapped[str] = mapped_column(String(9))  # "2026/2027"
    turno_id: Mapped[int] = mapped_column(ForeignKey("turno.id"))
    curso_id: Mapped[int] = mapped_column(ForeignKey("curso.id"))
    classe_id: Mapped[int] = mapped_column(ForeignKey("classe.id"))

    turno: Mapped[Turno] = relationship()
    curso: Mapped[Curso] = relationship()
    classe: Mapped[Classe] = relationship()