from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class NomePostRequest(BaseModel):
    nome: str

nomi = []

@app.post("/nome")
def post_nome(nomeReq:NomePostRequest):
    nomi.append(nomeReq.nome)

@app.get("/nome")
def get_nome():
    return nomi

@app.delete("/nome/{nome}")
def delete_nome(nome: str):
    try:
        nomi.remove(nome)
        return {"message": f"Nome '{nome}' rimosso"}
    except ValueError:
        return {"error": "Nome non trovato"}

@app.get("/")
def saluta():
    return {"message":"Ciao!"}

