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
        serializer = VideoSerializer(videos, many=True)
        return Response(serializer.data)


class VideoLikeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, video_id):
        video = get_object_or_404(Video, id=video_id)
        is_like = request.data.get('is_like', True)
        
        like, created = VideoLike.objects.get_or_create(
            user=request.user,
            video=video,
            defaults={'is_like': is_like}
        )
        
        if not created:
            if like.is_like == is_like:
                # User clicked same button, remove like/dislike
                like.delete()
                return Response({
                    'likes_count': video.get_likes_count(),
                    'dislikes_count': video.get_dislikes_count(),
                    'user_liked': None,
                    'user_disliked': None
                })
            else:
                # User changed from like to dislike or vice versa
                like.is_like = is_like
                like.save()
        
        return Response({
            'likes_count': video.get_likes_count(),
            'dislikes_count': video.get_dislikes_count(),
            'user_liked': is_like if is_like else None,
            'user_disliked': not is_like if not is_like else None
        })


class VideoFavoriteView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, video_id):
        video = get_object_or_404(Video, id=video_id)
        favorite, created = VideoFavorite.objects.get_or_create(
            user=request.user,
            video=video
        )
        
        if not created:
            favorite.delete()
            return Response({'is_favorite': False})
        
        return Response({'is_favorite': True})


class CommentListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, video_id):
        video = get_object_or_404(Video, id=video_id)
        comments = Comment.objects.filter(video=video, parent=None).order_by('-created_at')
        
        comments_data = []
        for comment in comments:
            # Get replies for this comment
    def get(self, request):
        videos = Video.objects.all()
        serializer = VideoSerializer(videos, many=True)
        return Response(serializer.data)
