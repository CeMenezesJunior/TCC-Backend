from fastapi import FastAPI, Depends, HTTPException, Header
from pydantic import BaseModel
import os

app = FastAPI()

class Login(BaseModel):
    email: str
    senha: str

class Pedido(BaseModel):
    id: int
    rota: str
    zonas: str


token = ""

def get_porcentagem_pedidos(id: int):
    return {
        "pedido":{id},
        "rota":"A",
        "porcentagem": 50
        }

def validar_token(token_retornado: str):
    token_retornado = token_retornado.removeprefix("Bearer ")
    if token_retornado == "inwecdxiuebndcwed":
        return 0
    raise HTTPException(
            status_code=401,
            detail="Credencial inválidas"
    )

@app.get("/")
def api_teste(authorization: str = Header()):
    validar_token(authorization)
    return {"mensagem":"Teste funcionou"}

@app.post("/autentication")
def autenticacao(login: Login):
    if login.email == "teste@teste.com" and login.senha == "123456":
        token = "inwecdxiuebndcwed"
        return token
    raise HTTPException(
        status_code=401,
        detail="Credencial inválidas"
    )

@app.post("/pedido")
def criar_pedido(pedido:Pedido, authorization: str = Header()):
    validar_token(authorization)
    try:
        os.makedirs("pedido",exist_ok=True)
        with open(f"pedido/pedido{pedido.id}.txt","w",encoding="utf-8") as arquivo:
            arquivo.write(f"id: {pedido.id}\n")
            arquivo.write(f"rota: {pedido.rota}\n")
            arquivo.write(f"zona: {pedido.zonas}\n")

        return {"mensagem":"Dados criados e carregados!"}
    except:
        HTTPException(
            status_code=500,
            detail="Não foi possível criar o arquivo"
        )

@app.get("/pedido/carregamento/{id}")
def get_pedido_carregamento(id: int, authorization: str = Header()):
    validar_token(authorization)
    return get_porcentagem_pedidos(id)


