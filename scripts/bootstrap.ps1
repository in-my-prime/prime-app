python -m pip install -r requirements.txt
python manage.py makemigrations accounts groups contributions loans analytics payments notifications meetings reports billing
python manage.py migrate
python manage.py loaddata fixtures/sample_data.json
python manage.py seed_demo
python manage.py runserver
