from scanner import scanner_tiara
from fastapi import FastAPI
from pydantic import BaseModel

# uvicorn main:app --reload 

app = FastAPI()

class Dados(BaseModel):
    limite: int

@app.post("/iniciar")
def iniciar_contagem(dados: Dados):

    limite_tiaras = dados.limite

    print(f"Limite recebido: {limite_tiaras}")

    scanner_tiara()

    return {
        "status": "Recebido com sucesso!"
    }