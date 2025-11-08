from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from .database import Base

class Categoria(Base):
    __tablename__ = "categorias"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, unique=True, index=True, nullable=False)

class CentroTreinamento(Base):
    __tablename__ = "centros"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, unique=True, index=True, nullable=False)

class Atleta(Base):
    __tablename__ = "atletas"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True, nullable=False)
    cpf = Column(String, unique=True, index=True, nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    centro_id = Column(Integer, ForeignKey("centros.id"))

    categoria = relationship("Categoria", lazy="joined")
    centro = relationship("CentroTreinamento", lazy="joined")

    __table_args__ = (UniqueConstraint('cpf', name='uix_cpf'),)
