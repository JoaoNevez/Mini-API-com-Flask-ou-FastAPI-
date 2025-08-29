from fastapi import FastAPI

app = FastAPI(title="Mini API com FastAPI", version="1.0.0")

# Rota inicial
@app.get("/")
def root():
    return {"message": "🚀 Bem-vindo à Mini API com FastAPI!"}

# Retorna informações de um usuário fake
@app.get("/user/{user_id}")
def get_user(user_id: int):
    users = {
        1: {"nome": "Ana", "idade": 25, "cidade": "São Paulo"},
        2: {"nome": "Carlos", "idade": 30, "cidade": "Rio de Janeiro"},
        3: {"nome": "Mariana", "idade": 22, "cidade": "Belo Horizonte"},
    }
    return users.get(user_id, {"error": "Usuário não encontrado"})

# Lista de produtos fake
@app.get("/products")
def get_products():
    return [
        {"id": 1, "nome": "Notebook", "preco": 3500.00},
        {"id": 2, "nome": "Mouse", "preco": 120.00},
        {"id": 3, "nome": "Teclado Mecânico", "preco": 250.00},
    ]
