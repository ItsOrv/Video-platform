from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count, Sum, Avg, Q
from django.utils import timezone
from datetime import timedelta
from .models import VideoView, UserEngagement, VideoAnalytics, PlatformAnalytics
from videos.models import Video


@login_required
def user_analytics(request):
    """User's personal analytics dashboard"""
    user = request.user
    
    # Get user engagement metrics
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    
    recent_engagement = UserEngagement.objects.filter(
        user=user,
        date__gte=week_ago
    ).aggregate(
        total_watch_time=Sum('watch_time_minutes'),
        total_videos=Sum('videos_watched')
    )
    
    # Get user's video analytics if they're a creator
    user_videos = Video.objects.filter(uploaded_by=user)
    video_stats = user_videos.aggregate(
        total_views=Sum('views_count'),
        total_videos=Count('id'),
        avg_views=Avg('views_count')
    )
    
    context = {
        'recent_engagement': recent_engagement,
        'video_stats': video_stats,
        'user_videos': user_videos[:10],
    }
    return render(request, 'analytics/user_analytics.html', context)

