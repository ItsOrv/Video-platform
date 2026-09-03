"""
Celery tasks for video processing
"""
from celery import shared_task
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from PIL import Image
import os
import subprocess
from .models import Video


@shared_task
def process_video(video_id):
    """
    Process uploaded video: extract duration, generate thumbnail
    """
    try:
        video = Video.objects.get(id=video_id)
        
        # Extract video duration using ffprobe
        video_path = video.file.path
        if os.path.exists(video_path):
            try:
                # Get duration using ffprobe
                cmd = [
                    'ffprobe',
                    '-v', 'error',
                    '-show_entries', 'format=duration',
                    '-of', 'default=noprint_wrappers=1:nokey=1',
                    video_path
                ]
                result = subprocess.run(cmd, capture_output=True, text=True)
                if result.returncode == 0:
                    duration = int(float(result.stdout.strip()))
                    video.duration = duration
                    video.save(update_fields=['duration'])
            except Exception as e:
                print(f"Error extracting duration: {e}")
            
            # Generate thumbnail
            try:
                generate_thumbnail.delay(video_id)
            except:
                pass
        
    except Video.DoesNotExist:
        print(f"Video {video_id} not found")
    except Exception as e:
        print(f"Error processing video {video_id}: {e}")


@shared_task
def generate_thumbnail(video_id):
    """
    Generate thumbnail from video
    """
    try:
        video = Video.objects.get(id=video_id)
        
        if not video.file:
            return
        
        video_path = video.file.path
        
        if not os.path.exists(video_path):
            return
        
        # Generate thumbnail using ffmpeg
        thumbnail_path = video_path.replace('.mp4', '_thumb.jpg')
        
        try:
            cmd = [
