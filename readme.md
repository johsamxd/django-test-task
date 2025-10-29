# Тестовое задание: Веб-сервис для управления движением денежных средств (ДДС)

[Текст задания](https://drive.google.com/file/d/1vbPk2aiMe52pDFW57zMUDMaW7rqrHypc/view)

## Инструкция по запуску

1. Клонировать репозиторий

```
git clone https://github.com/johsamxd/django-test-task.git

cd django-test-task
```

2. Создать файлы .env, docker-compose и entrypoint.sh в директориях где находятся их соответствующие "example" файлы и вставить значения из example файлов в оригинальные файлы, либо указать свои конфигурации

3. В папке проекта запусть docker-compose

```
docker-compose up --build -d
```

4. Проверьте запуск:

- Панель администратора будет доступен по адресу http://127.0.0.1:8000/admin или по указанному вами в настройках адресу (логин: 123@123.ru, пароль: 123 — создан seeder'ом).
- Swagger-документация доступна по адресу http://127.0.0.1:8000/docs/transactions/

## Результат

![main page](/screenshots/image.png)

![edit page](/screenshots/image-1.png)

![swagger](/screenshots/image-2.png)
