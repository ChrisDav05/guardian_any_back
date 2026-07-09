from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI(title="Guardian Any API", description="Back-end para análise de estímulo em vídeos")

# Configuração de CORS para permitir que o Angular acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # URL padrão do seu front-end Angular
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo de dados para receber o link do Front-end
class VideoRequest(BaseModel):
    url: str

@app.post("/api/analisar")
def analisar_video(request: VideoRequest):
    if not request.url:
        raise HTTPException(status_code=400, detail="A URL do vídeo é obrigatória.")
    
    # Lista de classes possíveis para simulação rápida
    classes_possiveis = [
        {"classe": "estimulante", "classeText": "Altamente Estimulante"},
        {"classe": "moderado", "classeText": "Moderado"},
        {"classe": "pouco-estimulante", "classeText": "Pouco Estimulante"}
    ]
    
    # Seleção aleatória para simular a classificação por IA
    resultado = random.choice(classes_possiveis)
    
    # Retorna o resultado estruturado exatamente como o seu HomeComponent espera
    return {
        "classe": resultado["classe"],
        "classeText": resultado["classeText"],
        "histograma": "https://placehold.co/600x400/e2e8f0/475569?text=Histograma+Real+Python"
    }   

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)