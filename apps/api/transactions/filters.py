from django.contrib.admin.filters import RelatedFieldListFilter
from transactions.models import TransactionCategory


class CategoryListFilter(RelatedFieldListFilter):
    def __init__(self, field, request, params, model, model_admin, field_path):
        super().__init__(field, request, params, model, model_admin, field_path)
        self.lookup_choices = [(obj.pk, str(obj)) for obj in TransactionCategory.objects.filter(parent__isnull=True)]


class SubCategoryListFilter(RelatedFieldListFilter):
    def __init__(self, field, request, params, model, model_admin, field_path):
        super().__init__(field, request, params, model, model_admin, field_path)
        self.lookup_choices = [(obj.pk, str(obj)) for obj in TransactionCategory.objects.filter(parent__isnull=False)]