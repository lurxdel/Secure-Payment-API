from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from django_ratelimit.decorators import ratelimit
import logging
import json
from .models import SecurePayment

# Get the secure logger configured in settings.py
logger = logging.getLogger('payments')

@csrf_exempt
@ratelimit(key='ip', rate='5/m', block=True)
def login_view(request):
    """
    Part C & D: Rate limited login view with secure logging.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            
            user = authenticate(username=username, password=password)
            if user is not None:
                # In a real app we'd issue a JWT here
                return JsonResponse({'message': 'Login successful'})
            else:
                # Part D: Secure Logging
                logger.warning(f"Multiple failed login attempts detected for IP: {request.META.get('REMOTE_ADDR')}")
                return JsonResponse({'error': 'Invalid credentials'}, status=401)
                
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def submit_payment(request):
    """
    Endpoint to test Part B: Data Encryption
    """
    if request.method == 'POST':
        if not request.user.is_authenticated:
            # We bypass real auth checks for test purposes, but normally would check
            # For testing with simple requests, we'll try to get user 1
            from django.contrib.auth.models import User
            user = User.objects.first()
            if not user:
                return JsonResponse({'error': 'No users exist to assign payment to.'}, status=400)
        else:
            user = request.user

        try:
            data = json.loads(request.body)
            card_data = data.get('card_number')
            
            if not card_data:
                return JsonResponse({'error': 'card_number is required'}, status=400)
            
            # Create the payment securely
            payment = SecurePayment(user=user)
            payment.set_card_data(card_data)
            payment.save()
            
            return JsonResponse({
                'message': 'Payment securely stored', 
                'encrypted_data_stored': payment.encrypted_card_data
            }, status=201)
            
        except Exception as e:
            logger.error(f"Error processing payment: {str(e)}")
            return JsonResponse({'error': 'Invalid encrypted payloads or malformed requests'}, status=400)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

