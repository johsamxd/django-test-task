from django.core.management.base import BaseCommand
from transactions.models import (
    Transaction,
    TransactionStatus,
    TransactionType,
    TransactionCategory,
)
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seeder для начальных данных: статусы, типы, категории, подкатегории и транзакции'

    def handle(self, *args, **options):
        self.stdout.write('Запуск сидера начальных данных...')

        statuses_data = [
            {'name': 'Бизнес'},
            {'name': 'Личное'},
            {'name': 'Налог'},
        ]
        statuses = {}
        for data in statuses_data:
            status, created = TransactionStatus.objects.get_or_create(name=data['name'])
            statuses[data['name']] = status
            if created:
                self.stdout.write(f'Создан статус: {status.name}')


        types_data = [
            {'name': 'Пополнение'},
            {'name': 'Списание'},
        ]
        types = {}
        for data in types_data:
            transaction_type, created = TransactionType.objects.get_or_create(name=data['name'])
            types[data['name']] = transaction_type
            if created:
                self.stdout.write(f'Создан тип: {transaction_type.name}')


        categories_data = [
            {'name': 'Инфраструктура', 'transaction_type': 'Пополнение'},
            {'name': 'Маркетинг', 'transaction_type': 'Списание'},
        ]
        categories = {}
        for data in categories_data:
            transaction_type_obj = types[data['transaction_type']]
            category, created = TransactionCategory.objects.get_or_create(name=data['name'], transaction_type=transaction_type_obj)
            categories[data['name']] = category
            if created:
                self.stdout.write(f'Создана категория: {category.name}')


        subcategories_data = [
            {'name': 'VPS', 'parent': categories['Инфраструктура']},
            {'name': 'Proxy', 'parent': categories['Инфраструктура']},
            {'name': 'Farpost', 'parent': categories['Маркетинг']},
            {'name': 'Avito', 'parent': categories['Маркетинг']},
        ]
        subcategories = {}
        for data in subcategories_data:
            transaction_type_obj = data['parent'].transaction_type
            subcategory, created = TransactionCategory.objects.get_or_create(
                name=data['name'],
                parent=data['parent'],
                transaction_type=transaction_type_obj
            )
            subcategories[data['name']] = subcategory
            if created:
                self.stdout.write(f'Создана подкатегория: {subcategory.name}')


        transactions_data = [
            {
                'created_at': timezone.now().date(),
                'status': statuses['Бизнес'],
                'transaction_type': types['Пополнение'],
                'category': categories['Инфраструктура'],
                'subcategory': subcategories['VPS'],
                'amount': 1000.00,
                'comment': 'Пополнение за VPS-сервер',
            },
            {
                'created_at': timezone.now(),
                'status': statuses['Личное'],
                'transaction_type': types['Списание'],
                'category': categories['Маркетинг'],
                'subcategory': subcategories['Avito'],
                'amount': 500.00,
                'comment': 'Расходы на рекламу в Avito',
            },
            {
                'created_at': timezone.now(),
                'status': statuses['Налог'],
                'transaction_type': types['Списание'],
                'category': categories['Инфраструктура'],
                'subcategory': subcategories['Proxy'],
                'amount': 2000.00,
                'comment': "",
            },
        ]
        for data in transactions_data:
            transaction, created = Transaction.objects.get_or_create(
                amount=data['amount'],
                transaction_type=data['transaction_type'],
                category=data['category'],
                subcategory=data['subcategory'],
                status=data['status'],
                defaults={
                    'created_at': data['created_at'],
                    'comment': data['comment']
                }
            )
            if created:
                self.stdout.write(f'Создана транзакция: {transaction.transaction_type.name} {transaction.amount} р. ({transaction.status.name})')

        self.stdout.write(self.style.SUCCESS('Сидер завершён успешно!'))
