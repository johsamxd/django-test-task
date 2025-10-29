from django_filters import rest_framework as filters
from django.contrib.admin.filters import RelatedFieldListFilter

from transactions.models import (
    Transaction,
    TransactionStatus,
    TransactionType,
    TransactionCategory,
)


class TransactionFilter(filters.FilterSet):
    starts_at = filters.DateTimeFilter(field_name='created_at', lookup_expr='gte', label='Starts At')
    ends_at = filters.DateTimeFilter(field_name='created_at', lookup_expr='lte', label='Ends At')
    ordering = filters.OrderingFilter(
        fields=("created_at")
    )

    class Meta:
        model = Transaction
        fields = {
            "status": ["exact"],
            "transaction_type": ["exact"],
            "category": ["exact"],
            "subcategory": ["exact"],
        }


class TransactionStatusFilter(filters.FilterSet):

    class Meta:
        model = TransactionStatus
        fields = {
            "name": ["icontains"],
        }


class TransactionTypeFilter(filters.FilterSet):

    class Meta:
        model = TransactionType
        fields = {
            "name": ["icontains"],
        }


class TransactionCategoryFilter(filters.FilterSet):

    class Meta:
        model = TransactionCategory
        fields = {
            "name": ["icontains"],
        }


class CategoryListFilter(RelatedFieldListFilter):
    def __init__(self, field, request, params, model, model_admin, field_path):
        super().__init__(field, request, params, model, model_admin, field_path)
        self.lookup_choices = [(obj.pk, str(obj)) for obj in TransactionCategory.objects.filter(parent__isnull=True)]


class SubCategoryListFilter(RelatedFieldListFilter):
    def __init__(self, field, request, params, model, model_admin, field_path):
        super().__init__(field, request, params, model, model_admin, field_path)
        self.lookup_choices = [(obj.pk, str(obj)) for obj in TransactionCategory.objects.filter(parent__isnull=False)]