from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Q, Count
from datetime import datetime, timedelta
from .models import Video, VideoLike, VideoFavorite, Comment, CommentLike, WatchHistory, Playlist, PlaylistVideo
from .serializers import VideoSerializer
import json

class VideoListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        videos = Video.objects.filter(is_active=True)
    permission_classes = [IsAuthenticated]

    def get(self, request):
        videos = Video.objects.all()
        serializer = VideoSerializer(videos, many=True)
        return Response(serializer.data)
