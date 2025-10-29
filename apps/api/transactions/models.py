from django.db import models
from django.utils import timezone


class TransactionStatus(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название"
    )
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Статус"
        verbose_name_plural = "Статусы"


class TransactionType(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название"
    )
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"


class TransactionCategory(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название"
    )
    transaction_type = models.ForeignKey(
        TransactionType,
        on_delete=models.CASCADE,
        verbose_name="Тип"
    )
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='subcategories',
        verbose_name="Родительская категория"
    )
    
    def __str__(self):
        if self.parent:
            return f"{self.name}"
        return self.name
    
    class Meta:
        verbose_name = "Категория / подкатегория"
        verbose_name_plural = "Категории / подкатегории"
        unique_together = ('name', 'parent') 


def current_date():
    return timezone.now().date()


class Transaction(models.Model):
    created_at = models.DateField(
        default=current_date,
        editable=True,
        verbose_name="Дата создания"
    )
    status = models.ForeignKey(
        TransactionStatus,
        on_delete=models.CASCADE,
        verbose_name="Статус"
    )
    transaction_type = models.ForeignKey(
        TransactionType,
        on_delete=models.CASCADE,
        verbose_name="Тип"
    )
    category = models.ForeignKey(
        TransactionCategory,
        on_delete=models.CASCADE,
        verbose_name="Категория",
        related_name='transactions'
    )
    subcategory = models.ForeignKey(
        TransactionCategory,
        on_delete=models.CASCADE,
        verbose_name="Подкатегория",
        related_name='subtransactions'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Сумма (руб.)"
    )
    comment = models.TextField(
        blank=True,
        verbose_name="Комментарий"
    )
    
    def __str__(self):
        return f"{self.transaction_type} {self.amount} руб. ({self.created_at})"
    
    class Meta:
        verbose_name = "Транзакция"
        verbose_name_plural = "Транзакции"
        ordering = ['-created_at']