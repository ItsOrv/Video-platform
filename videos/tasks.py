"""
Celery tasks for video processing
"""
from celery import shared_task
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from PIL import Image
import os
