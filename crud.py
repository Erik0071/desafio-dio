from sqlalchemy.orm import Session
from . import models, schemas

def get_atleta(db: Session, atleta_id: int):
    return db.query(models.Atleta).filter(models.Atleta.id == atleta_id).first()

def get_atletas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Atleta).offset(skip).limit(limit).all()

def find_atletas(db: Session, nome: str = None, cpf: str = None):
    q = db.query(models.Atleta)
    if nome:
        q = q.filter(models.Atleta.nome.ilike(f"%{nome}%"))
    if cpf:
        q = q.filter(models.Atleta.cpf == cpf)
    return q.all()

def create_atleta(db: Session, atleta: schemas.AtletaCreate):
    db_obj = models.Atleta(**atleta.dict())
    db.add(db_obj)
    db.flush()
    return db_obj
