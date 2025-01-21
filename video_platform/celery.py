from __future__ import absolute_import, unicode_literals
import os
from celery import Celery

# تنظیمات پروژه
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'video_platform.settings')

app = Celery('video_platform')

# تنظیمات Celery
app.config_from_object('django.conf:settings', namespace='CELERY')

