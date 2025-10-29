from django.urls import path, include
from drf_spectacular.views import SpectacularJSONAPIView, SpectacularSwaggerView

from src.settings import BUILD
from src.api_urls import transactions_urls


class TransactionsSpectacularAPIView(SpectacularJSONAPIView):
    urlconf = transactions_urls
    custom_settings = {
        "TITLE": "Transactions API",
        'VERSION': '0.1.0',
        "SCHEMA_PATH_PREFIX": r"/api/v[0-9]",
    }

class TransactionsSpectacularSwaggerView(SpectacularSwaggerView):
    match BUILD:
        case "LOCAL":
            url = '/schema/transactions'
        case "DEV":
            url = '/schema/transactions'

urlpatterns = [
    path("api/v1/", include("transactions.api.v1.urls")),
    path("schema/transactions/", TransactionsSpectacularAPIView.as_view(), name="schema-transactions"),
    path("docs/transactions/", TransactionsSpectacularSwaggerView.as_view(), name="swagger-ui-transactions"),
]