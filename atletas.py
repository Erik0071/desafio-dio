from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from typing import Optional, List
from fastapi_pagination import Page, add_pagination, paginate

from .. import crud, schemas, models
from ..deps import get_db

router = APIRouter(prefix="/atletas", tags=["Atletas"])

@router.post("/", response_model=schemas.AtletaOut)
def criar_atleta(atleta_in: schemas.AtletaCreate, db: Session = Depends(get_db)):
    try:
        atleta_db = crud.create_atleta(db, atleta_in)
        db.commit()
        db.refresh(atleta_db)
        return atleta_db
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=303, detail="Já existe um atleta cadastrado com o CPF informado")

@router.get("/", response_model=Page[schemas.AtletaOut])
def listar_atletas(
    nome: Optional[str] = Query(None, description="Filtrar por nome (parcial)"),
    cpf: Optional[str] = Query(None, description="Filtrar por CPF (exato)"),
    db: Session = Depends(get_db),
):
    # Se houver filtros, use find_atletas (não paginado) antes de paginate
    if nome or cpf:
        result = crud.find_atletas(db, nome=nome, cpf=cpf)
        return paginate(result)

    atletas = db.query(models.Atleta).all()
    return paginate(atletas)

add_pagination(router)
