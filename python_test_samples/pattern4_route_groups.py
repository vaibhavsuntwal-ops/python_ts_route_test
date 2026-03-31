# Pattern 4: Route grouping with prefix
# Covers: FastAPI include_router, Flask register_blueprint, Sanic blueprint

# ============================================================
# FastAPI — include_router
# ============================================================
from fastapi import FastAPI, APIRouter

app = FastAPI()
user_router = APIRouter(prefix="/users")
item_router = APIRouter(prefix="/items")
admin_router = APIRouter()


@user_router.get("/")
async def list_users():
    return []


@user_router.get("/{user_id}")
async def get_user(user_id: int):
    return {"id": user_id}


@user_router.post("/")
async def create_user():
    return {"id": 1}


@item_router.get("/")
async def list_items():
    return []


@item_router.get("/{item_id}")
async def get_item(item_id: int):
    return {"id": item_id}


@admin_router.get("/dashboard")
async def admin_dashboard():
    return {"stats": {}}


# Grouping with prefix
app.include_router(user_router, prefix="/api/v1")
app.include_router(item_router, prefix="/api/v1")
app.include_router(admin_router, prefix="/admin")


# Nested router grouping
v2_router = APIRouter()
v2_user_router = APIRouter(prefix="/users")


@v2_user_router.get("/")
async def v2_list_users():
    return []


v2_router.include_router(v2_user_router, prefix="/api/v2")
app.include_router(v2_router, prefix="")


# ============================================================
# Flask — register_blueprint
# ============================================================
from flask import Flask, Blueprint

flask_app = Flask(__name__)

user_bp = Blueprint("users", __name__)
item_bp = Blueprint("items", __name__)
admin_bp = Blueprint("admin", __name__)


@user_bp.route("/", methods=["GET"])
def flask_list_users():
    return []


@user_bp.route("/<int:user_id>", methods=["GET"])
def flask_get_user(user_id):
    return {"id": user_id}


@user_bp.route("/", methods=["POST"])
def flask_create_user():
    return {"id": 1}


@item_bp.route("/", methods=["GET"])
def flask_list_items():
    return []


@item_bp.route("/<int:item_id>", methods=["GET"])
def flask_get_item(item_id):
    return {"id": item_id}


@admin_bp.route("/dashboard", methods=["GET"])
def flask_admin_dashboard():
    return {"stats": {}}


# Grouping with url_prefix
flask_app.register_blueprint(user_bp, url_prefix="/api/v1/users")
flask_app.register_blueprint(item_bp, url_prefix="/api/v1/items")
flask_app.register_blueprint(admin_bp, url_prefix="/admin")


# Nested blueprints (Flask 2.0+)
api_bp = Blueprint("api", __name__)
api_bp.register_blueprint(user_bp, url_prefix="/users")
api_bp.register_blueprint(item_bp, url_prefix="/items")
flask_app.register_blueprint(api_bp, url_prefix="/api/v2")


# ============================================================
# Sanic — blueprint
# ============================================================
from sanic import Sanic, Blueprint as SanicBlueprint

sanic_app = Sanic("MyApp")

user_sbp = SanicBlueprint("users", url_prefix="/users")
item_sbp = SanicBlueprint("items", url_prefix="/items")


@user_sbp.get("/")
async def sanic_list_users(request):
    return []


@user_sbp.get("/<user_id:int>")
async def sanic_get_user(request, user_id):
    return {"id": user_id}


@user_sbp.post("/")
async def sanic_create_user(request):
    return {"id": 1}


@item_sbp.get("/")
async def sanic_list_items(request):
    return []


@item_sbp.get("/<item_id:int>")
async def sanic_get_item(request, item_id):
    return {"id": item_id}


# Grouping
sanic_app.blueprint(user_sbp, url_prefix="/api/v1/users")
sanic_app.blueprint(item_sbp, url_prefix="/api/v1/items")

# Sanic blueprint group
from sanic import Blueprint as SBP

group = SBP.group(user_sbp, item_sbp, url_prefix="/api/v3")
sanic_app.blueprint(group)


# ============================================================
# Edge cases
# ============================================================

# Blueprint registered from another module's attribute
from other_module import routes_bp

flask_app.register_blueprint(routes_bp, url_prefix="/external")

# Router with empty prefix
app.include_router(user_router, prefix="")

# Router with trailing slash
app.include_router(item_router, prefix="/api/v1/")
