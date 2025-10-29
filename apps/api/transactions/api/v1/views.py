from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet

from transactions.api.v1.serializers import (
    TransactionSerializer,
    TransactionStatusSerializer,
    TransactionTypeSerializer,
    TransactionCategorySerializer
)

from transactions.filters import (
    TransactionFilter,
    TransactionStatusFilter,
    TransactionTypeFilter,
    TransactionCategoryFilter,
)

from transactions.models import (
    Transaction,
    TransactionStatus,
    TransactionType,
    TransactionCategory,
)


class TransactionViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    filterset_class = TransactionFilter


class TransactionStatusViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = TransactionStatus.objects.all()
    serializer_class = TransactionStatusSerializer
    filterset_class = TransactionStatusFilter


class TransactionTypeViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = TransactionType.objects.all()
    serializer_class = TransactionTypeSerializer
    filterset_class = TransactionTypeFilter


class TransactionCategoryViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = TransactionCategory.objects.all()
    serializer_class = TransactionCategorySerializer
    filterset_class = TransactionCategoryFilter