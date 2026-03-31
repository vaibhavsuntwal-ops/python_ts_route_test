# Pattern 3a: obj.add_route("/path", handler) — Programmatic route registration
# Covers: Falcon, aiohttp

# ============================================================
# Falcon
# ============================================================
import falcon


class UserListResource:
    def on_get(self, req, resp):
        resp.media = []

    def on_post(self, req, resp):
        resp.media = {"id": 1}


class UserDetailResource:
    def on_get(self, req, resp, user_id):
        resp.media = {"id": user_id}

    def on_put(self, req, resp, user_id):
        resp.media = {"id": user_id, "updated": True}

    def on_delete(self, req, resp, user_id):
        resp.status = falcon.HTTP_204


class ItemResource:
    def on_get(self, req, resp, item_id):
        resp.media = {"id": item_id}

    def on_patch(self, req, resp, item_id):
        resp.media = {"id": item_id, "patched": True}


app = falcon.App()

app.add_route("/users", UserListResource())
app.add_route("/users/{user_id}", UserDetailResource())
app.add_route("/items/{item_id}", ItemResource())


# ============================================================
# Falcon with prefix via middleware/sink — less common
# ============================================================
class HealthResource:
    def on_get(self, req, resp):
        resp.media = {"status": "ok"}


app.add_route("/api/v1/health", HealthResource())


# ============================================================
# aiohttp
# ============================================================
from aiohttp import web


async def aiohttp_list_users(request):
    return web.json_response([])


async def aiohttp_get_user(request):
    user_id = request.match_info["user_id"]
    return web.json_response({"id": user_id})


async def aiohttp_create_user(request):
    return web.json_response({"id": 1})


async def aiohttp_update_user(request):
    user_id = request.match_info["user_id"]
    return web.json_response({"id": user_id})


async def aiohttp_delete_user(request):
    user_id = request.match_info["user_id"]
    return web.json_response({"deleted": True})


aiohttp_app = web.Application()

aiohttp_app.router.add_route("GET", "/users", aiohttp_list_users)
aiohttp_app.router.add_route("GET", "/users/{user_id}", aiohttp_get_user)
aiohttp_app.router.add_route("POST", "/users", aiohttp_create_user)
aiohttp_app.router.add_route("PUT", "/users/{user_id}", aiohttp_update_user)
aiohttp_app.router.add_route("DELETE", "/users/{user_id}", aiohttp_delete_user)

# aiohttp shorthand methods
aiohttp_app.router.add_get("/items", aiohttp_list_users)
aiohttp_app.router.add_post("/items", aiohttp_create_user)


# ============================================================
# Edge cases
# ============================================================

# Falcon — class instantiated inline vs variable
user_detail = UserDetailResource()
app.add_route("/v2/users/{user_id}", user_detail)

# Falcon — nested path params
class OrderItemResource:
    def on_get(self, req, resp, order_id, item_id):
        resp.media = {"order_id": order_id, "item_id": item_id}


app.add_route("/orders/{order_id}/items/{item_id}", OrderItemResource())