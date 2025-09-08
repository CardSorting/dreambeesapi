import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
app = Celery('dreambees_api')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
