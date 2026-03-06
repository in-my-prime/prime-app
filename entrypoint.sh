#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py collectstatic --noinput
python manage.py seed_demo || true

exec gunicorn MyChama.wsgi:application --bind 0.0.0.0:8000 --workers 3
