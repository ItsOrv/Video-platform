"""
Digital Rights Management utilities for video protection
"""
import os
import hashlib
import hmac
from django.conf import settings
from datetime import datetime, timedelta
import jwt


def generate_video_token(user, video, expires_in=3600):
    """
    Generate a secure token for video access
