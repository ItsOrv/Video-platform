from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json
from .models import Payment, Subscription, VideoPurchase
from accounts.models import UserProfile
from django.utils import timezone
from datetime import timedelta


@csrf_exempt
@require_POST
def payment_webhook(request):
    """
    Handle payment webhook from payment gateway
    """
    try:
        # Parse webhook payload
        # This is a generic implementation - adapt to your payment gateway
        payload = json.loads(request.body)
        
        transaction_id = payload.get('transaction_id')
        status = payload.get('status')
        amount = payload.get('amount')
        user_id = payload.get('user_id')
        
        if not all([transaction_id, status]):
            return JsonResponse({'error': 'Missing required fields'}, status=400)
        
        # Find payment
        try:
            payment = Payment.objects.get(transaction_id=transaction_id)
        except Payment.DoesNotExist:
            return JsonResponse({'error': 'Payment not found'}, status=404)
        
        # Update payment status
        if status == 'completed':
            payment.success = True
            payment.status = 'completed'
            payment.save()
            
            # Handle subscription payments
            if 'subscription' in payload.get('description', '').lower():
                subscription_type = payload.get('subscription_type', 'monthly')
                profile = payment.user.profile
                profile.subscription_type = subscription_type
                
                if subscription_type == 'monthly':
                    profile.subscription_expiry = timezone.now().date() + timedelta(days=30)
                else:
                    profile.subscription_expiry = timezone.now().date() + timedelta(days=365)
                
                profile.save()
                
                # Create subscription record
                Subscription.objects.get_or_create(
                    user=payment.user,
