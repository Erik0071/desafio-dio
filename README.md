# 🏋️‍♀️ workout_api (desafio-dio)

Projeto preparado para submissão ao desafio DIO. Estrutura mínima com módulo de atletas,
pronto para rodar localmente usando SQLite e uvicorn.

## Como usar

1. Descompacte o projeto:
   ```
   unzip desafio-dio.zip
   cd desafio-dio
   ```

2. Crie e ative um venv (opcional, mas recomendado):
   ```
   python -m venv venv
   source venv/bin/activate   # Linux / Mac
   venv\Scripts\activate    # Windows
   ```

3. Instale dependências:
   ```
   pip install -r requirements.txt
   ```

4. Rodar a API:
   ```
   uvicorn app.main:app --reload
   ```

5. Acesse docs:
   - Swagger: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc

## Git (quick setup)
Caso queira inicializar o repositório local e apontar para o remoto do GitHub:
```
git init
git add .
git commit -m "chore: inicializa projeto FastAPI com estrutura base"
git remote add origin https://github.com/Erik0071/desafio-dio.git
git branch -M main
git push -u origin main
```

## Observações
- Banco padrão: SQLite (`sqlite:///./desafio.db`)
- Endpoints principais em `app/routers/atletas.py`
- Tratamento de CPF duplicado retorna HTTP 303 conforme enunciado do desafio.
