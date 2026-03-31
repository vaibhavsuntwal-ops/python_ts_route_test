# Future Django REST Framework Routes — NOT yet implemented
# These are DRF-specific patterns that are left as future work.
#
# EXPECTED RESULTS (per section):
#
# Section 1 (router.register — Future A):
#   router.register("users", UserViewSet) should generate:
#     GET    /api/users/         → UserViewSet.list
#     POST   /api/users/         → UserViewSet.create
#     GET    /api/users/{pk}/    → UserViewSet.retrieve
#     PUT    /api/users/{pk}/    → UserViewSet.update
#     PATCH  /api/users/{pk}/    → UserViewSet.partial_update
#     DELETE /api/users/{pk}/    → UserViewSet.destroy
#   router.register("items", ItemViewSet, basename="item") should generate:
#     GET    /api/items/         → ItemViewSet.list
#     POST   /api/items/         → ItemViewSet.create
#     GET    /api/items/{pk}/    → ItemViewSet.retrieve
#     PUT    /api/items/{pk}/    → ItemViewSet.update
#     DELETE /api/items/{pk}/    → ItemViewSet.destroy
#   (partial_update missing because ItemViewSet doesn't define it)
#
# Section 2 (include(router.urls) — Future B):
#   path("api/", include(router.urls)) should store as route group:
#     prefix="api/", sub_router=router (resolve from variable → find .register() calls)
#
# Section 3 (@action decorator — Future C):
#   @action(detail=True, methods=["post"]) on activate should generate:
#     POST   /api/users/{pk}/activate/     → UserViewSet.activate
#   @action(detail=False, methods=["get"]) on recent should generate:
#     GET    /api/users/recent/            → UserViewSet.recent
#   @action(detail=True, methods=["post"], url_path="change-password") should generate:
#     POST   /api/users/{pk}/change-password/ → UserViewSet.change_password
#   @action(detail=True, methods=["get", "post"]) on comments should generate:
#     GET    /api/users/{pk}/comments/     → UserViewSet.comments
#     POST   /api/users/{pk}/comments/     → UserViewSet.comments
#
# Section 4 (ReadOnlyModelViewSet — Future A variant):
#   router.register("categories", CategoryViewSet) should generate only:
#     GET    /api/categories/         → CategoryViewSet.list
#     GET    /api/categories/{pk}/    → CategoryViewSet.retrieve
#   (no create/update/delete — ReadOnlyModelViewSet only has list + retrieve)
#
# Section 5 (custom basename and lookup_field — Future A variant):
#   router.register("posts", PostViewSet, basename="post") with lookup_field="slug"
#   should generate:
#     GET    /api/posts/              → PostViewSet.list
#     POST   /api/posts/              → PostViewSet.create
#     GET    /api/posts/{slug}/       → PostViewSet.retrieve
#     PUT    /api/posts/{slug}/       → PostViewSet.update
#     DELETE /api/posts/{slug}/       → PostViewSet.destroy
#
# Section 6 (nested routers — Future A extension):
#   Not commonly handled statically — document as out of scope


# ============================================================
# Section 1: DRF router.register — Future A
# ============================================================
from rest_framework.routers import DefaultRouter
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response


class UserViewSet(ModelViewSet):
    """Standard ModelViewSet — has list, create, retrieve, update, partial_update, destroy."""

    def list(self, request):
        return Response([])

    def create(self, request):
        return Response({"id": 1})

    def retrieve(self, request, pk=None):
        return Response({"id": pk})

    def update(self, request, pk=None):
        return Response({"id": pk, "updated": True})

    def partial_update(self, request, pk=None):
        return Response({"id": pk, "patched": True})

    def destroy(self, request, pk=None):
        return Response(status=204)


class ItemViewSet(ModelViewSet):
    """ItemViewSet without partial_update — should only generate 5 routes, not 6."""

    def list(self, request):
        return Response([])

    def create(self, request):
        return Response({"id": 1})

    def retrieve(self, request, pk=None):
        return Response({"id": pk})

    def update(self, request, pk=None):
        return Response({"id": pk, "updated": True})

    def destroy(self, request, pk=None):
        return Response(status=204)


router = DefaultRouter()
router.register("users", UserViewSet)
router.register("items", ItemViewSet, basename="item")


# ============================================================
# Section 2: DRF include(router.urls) — Future B
# ============================================================
from django.urls import path, include

urlpatterns = [
    path("api/", include(router.urls)),
]

# Also test with nested prefix
urlpatterns = [
    path("api/v1/", include(router.urls)),
]


# ============================================================
# Section 3: DRF @action decorator — Future C
# ============================================================
from rest_framework.decorators import action


class UserViewSetWithActions(ModelViewSet):
    """ViewSet with custom actions."""

    def list(self, request):
        return Response([])

    def retrieve(self, request, pk=None):
        return Response({"id": pk})

    # detail=True → route: /users/{pk}/activate/
    # methods=["post"] → only POST
    @action(detail=True, methods=["post"])
    def activate(self, request, pk=None):
        return Response({"activated": True})

    # detail=False → route: /users/recent/
    # methods=["get"] → only GET
    @action(detail=False, methods=["get"])
    def recent(self, request):
        return Response([])

    # detail=True, custom url_path → route: /users/{pk}/change-password/
    @action(detail=True, methods=["post"], url_path="change-password")
    def change_password(self, request, pk=None):
        return Response({"changed": True})

    # detail=True, multiple methods → 2 routes
    @action(detail=True, methods=["get", "post"])
    def comments(self, request, pk=None):
        if request.method == "GET":
            return Response([])
        return Response({"id": 1})

    # detail=False, custom url_path → route: /users/export-csv/
    @action(detail=False, methods=["get"], url_path="export-csv")
    def export_csv(self, request):
        return Response("csv data")


router2 = DefaultRouter()
router2.register("users", UserViewSetWithActions)

urlpatterns = [
    path("api/", include(router2.urls)),
]


# ============================================================
# Section 4: ReadOnlyModelViewSet — Future A variant
# ============================================================
from rest_framework.viewsets import ReadOnlyModelViewSet


class CategoryViewSet(ReadOnlyModelViewSet):
    """ReadOnly — only list + retrieve, no create/update/delete."""

    def list(self, request):
        return Response([])

    def retrieve(self, request, pk=None):
        return Response({"id": pk})


router3 = DefaultRouter()
router3.register("categories", CategoryViewSet)

urlpatterns = [
    path("api/", include(router3.urls)),
]


# ============================================================
# Section 5: Custom basename and lookup_field — Future A variant
# ============================================================


class PostViewSet(ModelViewSet):
    """Uses slug instead of pk for lookup."""

    lookup_field = "slug"

    def list(self, request):
        return Response([])

    def create(self, request):
        return Response({"slug": "new-post"})

    def retrieve(self, request, slug=None):
        return Response({"slug": slug})

    def update(self, request, slug=None):
        return Response({"slug": slug, "updated": True})

    def destroy(self, request, slug=None):
        return Response(status=204)


router4 = DefaultRouter()
router4.register("posts", PostViewSet, basename="post")

urlpatterns = [
    path("api/", include(router4.urls)),
]


# ============================================================
# Section 6: Nested routers (drf-nested-routers) — out of scope
# ============================================================
# from rest_framework_nested import routers as nested_routers
#
# parent_router = DefaultRouter()
# parent_router.register("users", UserViewSet)
#
# child_router = nested_routers.NestedDefaultRouter(parent_router, "users", lookup="user")
# child_router.register("posts", PostViewSet, basename="user-posts")
#
# This would generate: /users/{user_pk}/posts/, /users/{user_pk}/posts/{pk}/
# Requires third-party library — out of scope for static analysis
