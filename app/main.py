from fastapi import FastAPI, Depends
from app.db import SessionLocal
from app.models import Product
from app.redis_cache import Cache
from app.auth import create_token, require_role
import app.seed as seed


app = FastAPI()

# создаём БД и данные
@app.on_event("startup")
def startup():
    seed

# LOGIN
@app.post("/login")
def login(role: str):
    return {"access_token": create_token(role)}

# PRODUCTS
@app.get("/products")
def get_products(user = Depends(require_role(["user", "manager", "admin"]))):

    role = user["role"]
    key = f"products:{role}"

    cached = Cache.get(key)
    if cached:
        return {"source": "redis", "data": cached}

    db = SessionLocal()
    products = db.query(Product).filter(Product.role == role).all()

    result = [{"id": p.id, "name": p.name} for p in products]

    Cache.set(key, result)

    return {"source": "db", "data": result}