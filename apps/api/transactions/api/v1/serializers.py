from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from transactions.models import (
    Transaction,
    TransactionStatus,
    TransactionType,
    TransactionCategory,
)


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = "__all__"

    def validate(self, data):
        transaction_type = data.get('transaction_type')
        category = data.get('category')
        subcategory = data.get('subcategory')

        if category and transaction_type:
            if category.transaction_type != transaction_type:
                raise ValidationError({
                    'category': f'Выбранная категория "{category.name}" не соответствует типу транзакции "{transaction_type.name}". Пожалуйста, выберите категорию с типом "{transaction_type.name}".'
                })

        if subcategory and category:
            if subcategory.parent != category:
                raise ValidationError({
                    'subcategory': f'Выбранная подкатегория "{subcategory.name}" не принадлежит категории "{category.name}". Пожалуйста, выберите подкатегорию из категории "{category.name}".'
                })
        
        return data


class TransactionStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransactionStatus
        fields = "__all__"


class TransactionTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransactionType
        fields = "__all__"


class TransactionCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = TransactionCategory
        fields = "__all__"

    def validate(self, data):
        transaction_type = data.get('transaction_type')
        parent = data.get('parent')

        if parent and transaction_type:
            if parent.transaction_type != transaction_type:
                raise ValidationError({
                    'transaction_type': f'Выбранная тип "{transaction_type.name}" не соответствует типу транзакции "{parent.name}". Пожалуйста, выберите тип "{parent.transaction_type}".'
                })
        
        return data