from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Plataforma de Atendimento Inteligente",
    description="API para automação de atendimento com IA",
    version="2.0.0"
)

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}
