from django.contrib import admin
from .models import (
    Video, VideoLike, VideoFavorite,
    Comment, CommentLike, WatchHistory, Playlist,
    PlaylistVideo, UserFollow
)


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_by', 'is_active', 'is_premium', 'is_featured', 'views_count', 'uploaded_at')
    list_filter = ('is_active', 'is_premium', 'is_featured', 'category', 'uploaded_at')
    search_fields = ('title', 'description', 'uploaded_by__username')
    readonly_fields = ('uploaded_at', 'views_count')
    filter_horizontal = ('tags',)
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'uploaded_by', 'category', 'tags')
        }),
        ('Media', {
            'fields': ('file', 'thumbnail', 'duration')
        }),
        ('Settings', {
            'fields': ('is_active', 'is_premium', 'price', 'is_featured')
        }),
        ('Statistics', {
            'fields': ('views_count', 'uploaded_at')
        }),
    )


