# Pattern 1: @obj.method("/path") — Decorator with HTTP method name
# Covers: FastAPI, Flask 2.0+, Sanic, Starlette

# ============================================================
# FastAPI
# ============================================================
from fastapi import FastAPI, APIRouter, Query, Body
from pydantic import BaseModel

app = FastAPI()
router = APIRouter(prefix="/api/v1")


class UserCreate(BaseModel):
    name: str
    email: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: str


@app.get("/users")
async def list_users():
    return []


@app.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    return {"id": user_id, "name": "John", "email": "john@example.com"}


@app.post("/users")
async def create_user(user: UserCreate):
    return {"id": 1, **user.dict()}


@app.put("/users/{user_id}")
async def update_user(user_id: int, user: UserCreate):
    return {"id": user_id, **user.dict()}


@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    return {"deleted": True}


@app.patch("/users/{user_id}")
async def patch_user(user_id: int, name: str = Body(...)):
    return {"id": user_id, "name": name}


# Router-based routes (with prefix)
@router.get("/items")
async def list_items():
    return []


@router.get("/items/{item_id}")
async def get_item(item_id: int):
    return {"id": item_id}


@router.post("/items")
async def create_item(name: str = Body(...)):
    return {"id": 1, "name": name}


# Query params
@app.get("/search")
async def search(q: str = Query(...), limit: int = Query(10)):
    return {"q": q, "limit": limit}


# ============================================================
# Flask 2.0+
# ============================================================
from flask import Flask

flask_app = Flask(__name__)


@flask_app.get("/users")
def flask_list_users():
    return []


@flask_app.get("/users/<int:user_id>")
def flask_get_user(user_id):
    return {"id": user_id}


@flask_app.post("/users")
def flask_create_user():
    return {"id": 1}


@flask_app.put("/users/<int:user_id>")
def flask_update_user(user_id):
    return {"id": user_id}


@flask_app.delete("/users/<int:user_id>")
def flask_delete_user(user_id):
    return {"deleted": True}


@flask_app.patch("/users/<int:user_id>")
def flask_patch_user(user_id):
    return {"id": user_id}


# ============================================================
# Sanic
# ============================================================
from sanic import Sanic

sanic_app = Sanic("MyApp")


@sanic_app.get("/users")
async def sanic_list_users(request):
    return []


@sanic_app.get("/users/<user_id:int>")
async def sanic_get_user(request, user_id):
    return {"id": user_id}


@sanic_app.post("/users")
async def sanic_create_user(request):
    return {"id": 1}


@sanic_app.put("/users/<user_id:int>")
async def sanic_update_user(request, user_id):
    return {"id": user_id}


@sanic_app.delete("/users/<user_id:int>")
async def sanic_delete_user(request, user_id):
    return {"deleted": True}


# ============================================================
# Starlette (method-style, same as FastAPI since FastAPI wraps it)
# ============================================================
from starlette.applications import Starlette

starlette_app = Starlette()


@starlette_app.get("/users")
async def starlette_list_users(request):
    return []


@starlette_app.post("/users")
async def starlette_create_user(request):
    return {"id": 1}


# ============================================================
# FALSE POSITIVES — should NOT be extracted
# ============================================================
from redis import Redis
from some_cache import CacheClient

cache = Redis()
my_cache = CacheClient()


@cache.get("/users")
def cached_users():
    return []


@my_cache.delete("/old_entries")
def clear_cache():
    pass
