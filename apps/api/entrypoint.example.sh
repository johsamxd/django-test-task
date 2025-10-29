#!/bin/bash

python manage.py makemigrations
python manage.py migrate --no-input
python manage.py collectstatic --no-input
python manage.py seed_users
python manage.py seed_transactions
python manage.py makemigrations

gunicorn --workers 3 src.wsgi:application --bind 0.0.0.0:8000
