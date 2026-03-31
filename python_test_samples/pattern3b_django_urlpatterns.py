# Pattern 3b: path("url/", view) — URL config list
# Covers: Django, Django REST Framework
#
# EXPECTED RESULTS (per section):
#
# Section 1 (basic CBV):
#   /users/           → UserListView.get (GET), UserListView.post (POST)
#   /users/<int:pk>/  → UserDetailView.get (GET), UserDetailView.put (PUT), UserDetailView.delete (DELETE)
#   /users/create/    → UserCreateView — no class defined below, fallback to generic route (method="")
#
# Section 2 (function views with name):
#   /users/                      → user_views.list_users (method="")
#   /users/<int:user_id>/        → user_views.get_user (method="")
#   /users/                      → user_views.create_user (method="")
#   /users/<int:user_id>/        → user_views.update_user (method="")
#   /users/<int:user_id>/delete/ → user_views.delete_user (method="")
#   NOTE: name="..." kwargs should be filtered out, not captured as handler
#
# Section 3 (include):
#   api/v1/ → BackendRouteGroups with sub_router="users.urls"
#   api/v1/ → BackendRouteGroups with sub_router="items.urls"
#   admin/  → BackendRouteGroups with sub_router="admin.urls"
#
# Section 4 (re_path):
#   /^users$/              → UserListView.get (GET), UserListView.post (POST) — if class resolved
#   /^users/(?P<pk>...)$/  → UserDetailView.get (GET), etc. — if class resolved
#
# Section 5 (DRF router — NOT handled, future work):
#   router.register(...) — not captured
#   include(router.urls)  — include with attribute arg, not string — not captured
#
# Section 6 (DRF @action — NOT handled, future work):
#   @action decorator on ViewSets — not captured
#
# Section 7 (CBV resolution — class defined in same file):
#   /orders/               → OrderListView.get (GET), OrderListView.post (POST)
#   /orders/<int:pk>/      → OrderDetailView.get (GET), OrderDetailView.put (PUT), OrderDetailView.patch (PATCH), OrderDetailView.delete (DELETE)
#
# Section 8 (CBV without as_view — direct class reference):
#   /direct/ → DirectView — stored as generic (method=""), as_view() not called
#
# Section 9 (empty urlpatterns):
#   No routes extracted
#
# Section 10 (converter types):
#   /users/<int:pk>/          → views.get_user (method="")
#   /users/<str:username>/    → views.get_user_by_name (method="")
#   /users/<slug:slug>/       → views.get_user_by_slug (method="")
#   /users/<uuid:uuid>/       → views.get_user_by_uuid (method="")
#   /files/<path:file_path>/  → views.get_file (method="")

# ============================================================
# Section 1: Django — urls.py (basic CBV with as_view)
# ============================================================
from django.urls import path, include
from . import views

urlpatterns = [
    path("users/", views.UserListView.as_view()),
    path("users/<int:pk>/", views.UserDetailView.as_view()),
    path("users/create/", views.UserCreateView.as_view()),
]


# ============================================================
# Section 2: Django — urls.py (function views with name parameter)
# ============================================================
from django.urls import path
from . import views as user_views

urlpatterns = [
    path("users/", user_views.list_users, name="user-list"),
    path("users/<int:user_id>/", user_views.get_user, name="user-detail"),
    path("users/", user_views.create_user, name="user-create"),
    path("users/<int:user_id>/", user_views.update_user, name="user-update"),
    path("users/<int:user_id>/delete/", user_views.delete_user, name="user-delete"),
]


# ============================================================
# Section 3: Django — urls.py with include (nested URL configs)
# ============================================================
from django.urls import path, include

urlpatterns = [
    path("api/v1/", include("users.urls")),
    path("api/v1/", include("items.urls")),
    path("admin/", include("admin.urls")),
]


# ============================================================
# Section 4: Django — re_path (regex-based)
# ============================================================
from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r"^users/$", views.UserListView.as_view()),
    re_path(r"^users/(?P<pk>[0-9]+)/$", views.UserDetailView.as_view()),
]


# ============================================================
# Section 5: Django REST Framework — router-based (NOT handled — future work)
# ============================================================
from rest_framework.routers import DefaultRouter
from .viewsets import UserViewSet, ItemViewSet

router = DefaultRouter()
router.register("users", UserViewSet)
router.register("items", ItemViewSet, basename="item")

urlpatterns = [
    path("api/", include(router.urls)),
]


# ============================================================
# Section 6: Django REST Framework — @action decorator (NOT handled — future work)
# ============================================================
from rest_framework.decorators import action
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response


class UserViewSet(ModelViewSet):
    @action(detail=True, methods=["post"])
    def activate(self, request, pk=None):
        return Response({"activated": True})

    @action(detail=False, methods=["get"])
    def recent(self, request):
        return Response([])

    @action(detail=True, methods=["post"], url_path="change-password")
    def change_password(self, request, pk=None):
        return Response({"changed": True})


# ============================================================
# Section 7: Django — CBV resolution test (class defined in same file)
# ============================================================
from django.views import View
from django.http import JsonResponse


class OrderListView(View):
    def get(self, request):
        return JsonResponse([], safe=False)

    def post(self, request):
        return JsonResponse({"id": 1})


class OrderDetailView(View):
    def get(self, request, pk):
        return JsonResponse({"id": pk})

    def put(self, request, pk):
        return JsonResponse({"id": pk, "updated": True})

    def patch(self, request, pk):
        return JsonResponse({"id": pk, "patched": True})

    def delete(self, request, pk):
        return JsonResponse({"deleted": True})


urlpatterns = [
    path("orders/", OrderListView.as_view()),
    path("orders/<int:pk>/", OrderDetailView.as_view()),
]


# ============================================================
# Section 8: Django — CBV without as_view (edge case)
# ============================================================
class DirectView(View):
    def get(self, request):
        return JsonResponse({"direct": True})


# Direct class reference without .as_view() — not a valid Django usage
# but we should handle it gracefully (store as generic route)
urlpatterns = [
    path("direct/", DirectView),
]


# ============================================================
# Section 9: Empty urlpatterns
# ============================================================
urlpatterns = []


# ============================================================
# Section 10: Path with converter types (function views)
# ============================================================
urlpatterns = [
    path("users/<int:pk>/", views.get_user),
    path("users/<str:username>/", views.get_user_by_name),
    path("users/<slug:slug>/", views.get_user_by_slug),
    path("users/<uuid:uuid>/", views.get_user_by_uuid),
    path("files/<path:file_path>/", views.get_file),
]


# ============================================================
# Class-Based Views referenced above (for CBV resolution)
# ============================================================
class UserListView(View):
    def get(self, request):
        return JsonResponse([], safe=False)

    def post(self, request):
        return JsonResponse({"id": 1})


class UserDetailView(View):
    def get(self, request, pk):
        return JsonResponse({"id": pk})

    def put(self, request, pk):
        return JsonResponse({"id": pk, "updated": True})

    def delete(self, request, pk):
        return JsonResponse({"deleted": True})
