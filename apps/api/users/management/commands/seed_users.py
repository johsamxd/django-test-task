from django.core.management.base import BaseCommand
from django.utils import timezone

from users.models import User

class Command(BaseCommand):
    help = 'Seeder для начальных данных и суперюзера'

    def handle(self, *args, **options):
        user, created = User.objects.get_or_create(
            email='123@123.ru',
            defaults={
                'first_name': 'Super',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            user.set_password('123')
            user.save()
            self.stdout.write(f'Создан суперюзер: {user.full_name} (email: {user.email})')
        else:
            self.stdout.write(f'Суперюзер уже существует: {user.full_name}')
