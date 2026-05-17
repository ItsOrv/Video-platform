from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import Payment, Subscription, VideoPurchase
from .services import process_payment
from videos.models import Video


@login_required
def process_video_payment(request, video_id):
    """Process payment for a premium video"""
    video = get_object_or_404(Video, id=video_id, is_premium=True)
    
    if request.user.has_paid_for_video(video):
        messages.info(request, 'You have already purchased this video.')
        return redirect('videos:video_detail', video_id=video_id)
    
    if request.method == 'POST':
        # Process payment
        transaction_id, success = process_payment(request.user, video.price)
        
        if success:
            # Create payment record
            payment = Payment.objects.create(
                user=request.user,
                amount=video.price,
                success=True,
                status='completed',
                transaction_id=transaction_id,
                payment_method=request.POST.get('payment_method', 'online'),
                description=f'Purchase of video: {video.title}'
            )
            
            # Create video purchase
            VideoPurchase.objects.create(
                user=request.user,
                video=video,
                payment=payment
            )
            
            messages.success(request, 'Payment successful! You can now watch this video.')
            return redirect('videos:video_detail', video_id=video_id)
        else:
            messages.error(request, 'Payment failed. Please try again.')
    
    context = {
