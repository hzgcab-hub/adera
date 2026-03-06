import requests
import json
from django.conf import settings
from django.urls import reverse

class ChapaPayment:
    """Chapa Payment Gateway Integration"""
    
    def __init__(self):
        self.secret_key = getattr(settings, 'CHAPA_SECRET_KEY', '')
        self.base_url = 'https://api.chapa.co/v1/'
        self.headers = {
            'Authorization': f'Bearer {self.secret_key}',
            'Content-Type': 'application/json'
        }
    
    def initialize_payment(self, booking, request):
        """
        Initialize payment with Chapa
        """
        # Generate unique transaction reference
        tx_ref = f"ADERA-{booking.id}-{booking.booking_date.strftime('%Y%m%d%H%M%S')}"
        
        # Prepare payment data
        payment_data = {
            "amount": str(booking.total_amount),
            "currency": "ETB",
            "email": booking.parent.email,
            "first_name": booking.parent.first_name,
            "last_name": booking.parent.last_name,
            "tx_ref": tx_ref,
            "callback_url": request.build_absolute_uri(reverse('payments:chapa_webhook')),
            "return_url": request.build_absolute_uri(reverse('payments:success', args=[booking.id])),
            "customization": {
                "title": "Adera Payment",
                "description": f"Booking with {booking.caregiver.user.get_full_name()}"
            }
        }
        
        # Call Chapa API
        try:
            response = requests.post(
                f"{self.base_url}transaction/initialize",
                json=payment_data,
                headers=self.headers
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('status') == 'success':
                    # Store tx_ref in booking for later reference
                    booking.transaction_ref = tx_ref
                    booking.save()
                    
                    return {
                        'success': True,
                        'checkout_url': result['data']['checkout_url'],
                        'tx_ref': tx_ref
                    }
            
            return {
                'success': False,
                'error': response.json().get('message', 'Payment initialization failed')
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def verify_payment(self, tx_ref):
        """
        Verify payment status with Chapa
        """
        try:
            response = requests.get(
                f"{self.base_url}transaction/verify/{tx_ref}",
                headers=self.headers
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('status') == 'success':
                    return {
                        'success': True,
                        'data': result['data']
                    }
            
            return {
                'success': False,
                'error': 'Payment verification failed'
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }