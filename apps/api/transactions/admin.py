from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from django_dynamic_admin_forms.admin import DynamicModelAdminMixin
from rangefilter.filters import DateRangeFilterBuilder

from transactions.models import TransactionStatus, TransactionType, TransactionCategory, Transaction
from transactions.filters import CategoryListFilter, SubCategoryListFilter


class CustomAdminSite(admin.AdminSite):
    def index(self, request, extra_context=None):
        return redirect(reverse('admin:transactions_transaction_changelist'))


class TransactionStatusAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


class TransactionTypeAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


class TransactionSubcategoryInline(admin.TabularInline):
    model = TransactionCategory
    fk_name = 'parent'
    extra = 0
    verbose_name = "Подкатегория"
    verbose_name_plural = "Подкатегории"


class TransactionCategoryAdmin(DynamicModelAdminMixin, admin.ModelAdmin):
    list_display = ('name', 'transaction_type', 'parent')
    list_filter = ('transaction_type',)
    search_fields = ('name',)
    fields = ('name', 'parent', 'transaction_type')
    dynamic_fields = ('transaction_type', 'parent')

    def get_inlines(self, request, obj=None):
        if obj is None:
            return []

        if obj.parent is None:
            return [TransactionSubcategoryInline]

        return []


    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'parent':
            kwargs['queryset'] = TransactionCategory.objects.filter(parent__isnull=True)

        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    
    def get_dynamic_transaction_type_field(self, data):
        parent = data.get("parent")

        if parent:
            queryset = TransactionType.objects.filter(name=parent.transaction_type)
            value = queryset.first()
        else:
            queryset = TransactionType.objects.all()
            value = data.get("transaction_type")
            
        hidden = not queryset.exists()

        return queryset, value, hidden


    def get_dynamic_parent_field(self, data):
        transaction_type = data.get("transaction_type")

        if transaction_type:
            queryset = TransactionCategory.objects.filter(transaction_type=transaction_type, parent__isnull=True)
        else:
            queryset = TransactionCategory.objects.all(parent__isnull=True)
            
        value = data.get("parent")
        hidden = not queryset.exists()

        return queryset, value, hidden


class TransactionAdmin(DynamicModelAdminMixin, admin.ModelAdmin):
    list_display = ('created_at', 'status', 'transaction_type', 'category', 'subcategory', 'amount', 'comment')
    list_filter = (('created_at', DateRangeFilterBuilder()), 'status', 'transaction_type', ('category', CategoryListFilter), ('subcategory', SubCategoryListFilter))
    ordering = ['-created_at']
    dynamic_fields = ('transaction_type', 'category', 'subcategory',)
    fieldsets = (
        ('Основная информация', {
            'fields': ('created_at', 'status', 'transaction_type')
        }),
        ('Категории', {
            'fields': ('category', 'subcategory')
        }),
        ('Детали', {
            'fields': ('amount', 'comment')
        }),
    )


    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'category':
            kwargs['queryset'] = TransactionCategory.objects.filter(parent__isnull=True)
        elif db_field.name == 'subcategory':
            kwargs['queryset'] = TransactionCategory.objects.filter(parent__isnull=False)
        
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


    def get_dynamic_transaction_type_field(self, data):
        category = data.get("category")
        subcategory = data.get("subcategory")

        if subcategory:
            parent_category = subcategory.parent
            if parent_category:
                queryset = TransactionType.objects.filter(name=parent_category.transaction_type)
                value = queryset.first()
            else:
                queryset = TransactionType.objects.none()
                value = None
        elif category:
            queryset = TransactionType.objects.filter(name=category.transaction_type)
            value = queryset.first()
        else:
            queryset = TransactionType.objects.all()
            value = data.get("transaction_type")
            
        hidden = not queryset.exists()
        return queryset, value, hidden


    def get_dynamic_category_field(self, data):
        transaction_type = data.get("transaction_type")
        subcategory = data.get("subcategory")

        if subcategory:
            queryset = TransactionCategory.objects.filter(name=subcategory.parent)
            value = queryset.first()
        elif transaction_type:
            queryset = TransactionCategory.objects.filter(transaction_type=transaction_type, parent__isnull=True)
            value = data.get("category")
        else:
            queryset = TransactionCategory.objects.filter(parent__isnull=True)
            value = data.get("category")
            
        hidden = not queryset.exists()

        return queryset, value, hidden
            

    def get_dynamic_subcategory_field(self, data):
        transaction_type = data.get("transaction_type")
        category = data.get("category")

        if transaction_type:
            queryset = TransactionCategory.objects.filter(transaction_type=transaction_type, parent__isnull=False)
        elif category:
            queryset = TransactionCategory.objects.filter(parent=category)
        else:
            queryset = TransactionCategory.objects.filter(parent__isnull=False)
            
        value = data.get("subcategory")
        hidden = not queryset.exists()

        return queryset, value, hidden


admin_site = CustomAdminSite(name='custom_admin')
admin_site.register(Transaction, TransactionAdmin)
admin_site.register(TransactionStatus, TransactionStatusAdmin)
admin_site.register(TransactionType, TransactionTypeAdmin)
admin_site.register(TransactionCategory, TransactionCategoryAdmin)
