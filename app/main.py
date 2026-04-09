from fastapi import FastAPI
from app.routers import whatsapp

# instância da aplicação -> cria a aplicação web
app = FastAPI()

# registra as rotas definidas em outro arquivo (fazendo a conexão -> plugando módulos no sistema)
app.include_router(whatsapp.router)

@app.get("/")
def home():
    return {"message": "AI Calendar Agent running"}



