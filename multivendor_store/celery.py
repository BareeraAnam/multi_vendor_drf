import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'multivendor_store.settings')

app = Celery('multivendor_store')

app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()