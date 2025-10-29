from django.urls import path, include
from rest_framework import routers

from transactions.api.v1.views import (
    TransactionViewSet,
    TransactionStatusViewSet,
    TransactionTypeViewSet,
    TransactionCategoryViewSet,
)

router = routers.DefaultRouter()
router.register(r'transactions', TransactionViewSet, "transactions")
router.register(r'transactions-status', TransactionStatusViewSet, "transactions-status")
router.register(r'transactions-type', TransactionTypeViewSet, "transactions-type")
router.register(r'transactions-category', TransactionCategoryViewSet, "transactions-category")

urlpatterns = [
    path('', include(router.urls)),
]