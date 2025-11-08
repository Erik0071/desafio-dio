from fastapi import FastAPI
from .database import engine, Base
from .routers import atletas
import uvicorn

# importa models para criar tabelas (apenas para exemplo com sqlite)
from . import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="workout_api - DIO")

app.include_router(atletas.router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
