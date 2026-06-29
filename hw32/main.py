from fastapi import FastAPI, HTTPException

app = FastAPI()

# Глобальний список для збереження імен
users = []

def add_user(name: str):
    """Функція для додавання юзера з перевіркою"""
    if name in users:
        raise HTTPException(status_code=400, detail="Користувач вже існує")
    users.append(name)
    return {"message": f"Користувач {name} успішно доданий"}

@app.post("/users/{name}")
def create_user(name: str):
    return add_user(name)

@app.get("/users")
def get_users():
    return {"users": users}

@app.delete("/users/{name}")
def delete_user(name: str):
    if name not in users:
        raise HTTPException(status_code=404, detail="Користувач не знайдений")
    users.remove(name)
    return {"message": f"Користувач {name} видалений"}