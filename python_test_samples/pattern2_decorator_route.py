# Pattern 2: @obj.route("/path", methods=["GET"]) — Decorator with explicit methods kwarg
# Covers: Flask classic, Sanic .route(), Bottle, Starlette

# ============================================================
# Flask classic (all versions)
# ============================================================
from flask import Flask, Blueprint

app = Flask(__name__)
bp = Blueprint("users", __name__)


@app.route("/users", methods=["GET"])
def list_users():
    return []


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    return {"id": user_id}


@app.route("/users", methods=["POST"])
def create_user():
    return {"id": 1}


@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    return {"id": user_id}


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    return {"deleted": True}


@app.route("/users/<int:user_id>", methods=["PATCH"])
def patch_user(user_id):
    return {"id": user_id}


# Multiple methods on single route
@app.route("/items", methods=["GET", "POST"])
def items():
    return []


# Blueprint routes
@bp.route("/profile", methods=["GET"])
def get_profile():
    return {"name": "John"}


@bp.route("/profile", methods=["PUT"])
def update_profile():
    return {"updated": True}


@bp.route("/profile/avatar", methods=["POST"])
def upload_avatar():
    return {"uploaded": True}


# ============================================================
# Sanic .route()
# ============================================================
from sanic import Sanic

sanic_app = Sanic("MyApp")


@sanic_app.route("/users", methods=["GET"])
async def sanic_list_users(request):
    return []


@sanic_app.route("/users/<user_id:int>", methods=["GET"])
async def sanic_get_user(request, user_id):
    return {"id": user_id}


@sanic_app.route("/users", methods=["POST"])
async def sanic_create_user(request):
    return {"id": 1}


@sanic_app.route("/users/<user_id:int>", methods=["PUT", "PATCH"])
async def sanic_update_user(request, user_id):
    return {"id": user_id}


# ============================================================
# Bottle
# ============================================================
from bottle import Bottle

bottle_app = Bottle()


@bottle_app.route("/users", method="GET")
def bottle_list_users():
    return []


@bottle_app.route("/users/<user_id:int>", method="GET")
def bottle_get_user(user_id):
    return {"id": user_id}


@bottle_app.route("/users", method="POST")
def bottle_create_user():
    return {"id": 1}


@bottle_app.route("/users/<user_id:int>", method="PUT")
def bottle_update_user(user_id):
    return {"id": user_id}


@bottle_app.route("/users/<user_id:int>", method="DELETE")
def bottle_delete_user(user_id):
    return {"deleted": True}


# ============================================================
# Starlette .route()
# ============================================================
from starlette.applications import Starlette

starlette_app = Starlette()


@starlette_app.route("/users", methods=["GET"])
async def starlette_list_users(request):
    return []


@starlette_app.route("/users", methods=["POST"])
async def starlette_create_user(request):
    return {"id": 1}


# ============================================================
# Edge cases
# ============================================================

# Route with no methods — defaults to GET in most frameworks
@app.route("/health")
def health_check():
    return {"status": "ok"}


# Route with all methods
@app.route("/debug", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
def debug_endpoint():
    return {"debug": True}
