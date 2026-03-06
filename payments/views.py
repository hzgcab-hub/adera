from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from bookings.models import Booking
from .chapa_integration import ChapaPayment
import json

@login_required
def process_payment(request, booking_id):
    """Process payment with Chapa"""
    booking = get_object_or_404(Booking, id=booking_id, parent=request.user)
    
    if request.method == 'POST':
        # Get selected payment method
        payment_method = request.POST.get('payment_method')
        
        if payment_method == 'chapa':
            # Initialize Chapa payment
            chapa = ChapaPayment()
            result = chapa.initialize_payment(booking, request)
            
            if result['success']:
                # Redirect to Chapa checkout page
                return redirect(result['checkout_url'])
            else:
                messages.error(request, f"Payment failed: {result['error']}")
                return redirect('payments:process', booking_id=booking.id)
        
        elif payment_method == 'cash':
            # Cash on service
            booking.payment_status = 'pending'
            booking.status = 'confirmed'
            booking.save()
            messages.success(request, 'Booking confirmed! Please pay in cash on service day.')
            return redirect('bookings:detail', pk=booking.id)
        
        else:
            messages.info(request, "This payment method is coming soon. Please use Chapa for now.")
            return redirect('payments:process', booking_id=booking.id)
    
    context = {
        'booking': booking
    }
    return render(request, 'payments/process.html', context)

@csrf_exempt
def chapa_webhook(request):
    """
    Webhook endpoint for Chapa to send payment notifications
    """
    if request.method == 'POST':
        try:
            # Parse webhook data
            data = json.loads(request.body)
            
            # Get transaction reference
            tx_ref = data.get('tx_ref')
            
            # Find booking by transaction reference
            booking = Booking.objects.filter(transaction_ref=tx_ref).first()
            
            if booking:
                # Verify payment with Chapa
                chapa = ChapaPayment()
                verification = chapa.verify_payment(tx_ref)
                
                if verification['success'] and verification['data'].get('status') == 'success':
                    booking.payment_status = 'paid'
                    booking.status = 'confirmed'
                    booking.save()
                    
                    return JsonResponse({'status': 'success'})
            
            return JsonResponse({'status': 'failed'}, status=400)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@login_required
def payment_success(request, booking_id):
    """Payment success page"""
    booking = get_object_or_404(Booking, id=booking_id)
    # Update booking status (webhook should have done this, but just in case)
    booking.payment_status = 'paid'
    booking.status = 'confirmed'
    booking.save()
    
    messages.success(request, 'Payment successful! Your booking is confirmed.')
    return render(request, 'payments/success.html', {'booking': booking})

@login_required
def payment_cancel(request, booking_id):
    """Payment cancelled page"""
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, 'payments/cancel.html', {'booking': booking})