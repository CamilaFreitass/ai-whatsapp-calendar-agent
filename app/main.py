from fastapi import FastAPI
from app.routers import whatsapp

app = FastAPI()

# registra as rotas definidas em outro arquivo
app.include_router(whatsapp.router)

@app.get("/")
def home():
    return {"message": "AI Calendar Agent running"}



