from django.urls import path, include
from drf_spectacular.views import SpectacularJSONAPIView, SpectacularSwaggerView

from src.settings import BUILD
from src.api_urls import users_urls


class UsersSpectacularAPIView(SpectacularJSONAPIView):
    urlconf = users_urls
    custom_settings = {
        "TITLE": "Users API",
        "SCHEMA_PATH_PREFIX": r"/api/v[0-9]",
    }

class UsersSpectacularSwaggerView(SpectacularSwaggerView):
    match BUILD:
        case "LOCAL":
            url = '/schema/users'
        case "DEV":
            url = '/schema/users'

urlpatterns = [
    path("api/v1/", include("users.api.v1.urls")),
    path("schema/users/", UsersSpectacularAPIView.as_view(), name="schema-users"),
    path("docs/users/", UsersSpectacularSwaggerView.as_view(), name="swagger-ui-users"),
]