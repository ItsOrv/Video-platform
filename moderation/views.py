from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from .models import Report, ContentModeration, BannedUser
from videos.models import Video, Comment


@login_required
def report_content(request):
    """Allow users to report content"""
    if request.method == 'POST':
        report_type = request.POST.get('report_type')
        content_type = request.POST.get('content_type')
        content_id = request.POST.get('content_id')
        reason = request.POST.get('reason')
        
        if report_type and content_type and content_id and reason:
            Report.objects.create(
                reported_by=request.user,
                report_type=report_type,
                content_type=content_type,
                content_id=content_id,
                reason=reason
            )
            messages.success(request, 'Report submitted successfully. Thank you for helping keep our platform safe.')
            return redirect('home')
