from django.urls import path
from .views import users_api, frontend   # ✅ correct name

urlpatterns = [
    path("users/", users_api),
    path("", frontend),
]