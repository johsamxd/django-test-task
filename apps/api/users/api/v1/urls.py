from django.urls import path, include
from rest_framework import routers

from users.api.v1.views import UserViewSet

router = routers.DefaultRouter()
router.register(r'users', UserViewSet, "users")

urlpatterns = [
    path('', include(router.urls)),
]