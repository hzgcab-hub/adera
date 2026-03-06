from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Booking
from .forms import BookingForm
from caregivers.models import CaregiverProfile

@login_required
def booking_list(request):
    """List all bookings for the current user"""
    if request.user.user_type == 'parent':
        bookings = Booking.objects.filter(parent=request.user)
    elif request.user.user_type == 'caregiver':
        try:
            caregiver_profile = request.user.caregiver_profile
            bookings = Booking.objects.filter(caregiver=caregiver_profile)
        except:
            bookings = []
    else:
        bookings = []
    
    context = {
        'bookings': bookings
    }
    return render(request, 'bookings/list.html', context)

@login_required
def booking_detail(request, pk):
    """Show booking details"""
    booking = get_object_or_404(Booking, pk=pk)
    
    # Check if user has permission to view this booking
    if request.user != booking.parent and request.user != booking.caregiver.user:
        messages.error(request, "You don't have permission to view this booking.")
        return redirect('bookings:list')
    
    context = {
        'booking': booking
    }
    return render(request, 'bookings/detail.html', context)

@login_required
def create_booking(request):
    """Create new booking"""
    if request.user.user_type != 'parent':
        messages.error(request, "Only parents can create bookings.")
        return redirect('home')
    
    caregiver_id = request.GET.get('caregiver')
    caregiver = None
    
    if caregiver_id:
        caregiver = get_object_or_404(CaregiverProfile, id=caregiver_id, is_active=True)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.parent = request.user
            booking.caregiver = caregiver
            
            # Calculate total hours
            start = booking.start_time
            end = booking.end_time
            total_hours = (end.hour + end.minute/60) - (start.hour + start.minute/60)
            booking.total_hours = total_hours
            
            # Save the booking - model's save method will calculate amounts
            booking.save()
            
            messages.success(request, 'Booking created successfully! Please complete payment.')
            return redirect('payments:process', booking_id=booking.id)
        else:
            # If form is invalid, show errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = BookingForm()
    
    context = {
        'form': form,
        'caregiver': caregiver
    }
    return render(request, 'bookings/create.html', context)

@login_required
def track_booking(request, pk):
    """Track booking progress"""
    booking = get_object_or_404(Booking, pk=pk)
    
    # Check if user has permission
    if request.user != booking.parent and request.user != booking.caregiver.user:
        messages.error(request, "You don't have permission to track this booking.")
        return redirect('bookings:list')
    
    context = {
        'booking': booking
    }
    return render(request, 'bookings/track.html', context)

@login_required
def cancel_booking(request, pk):
    """Cancel booking"""
    booking = get_object_or_404(Booking, pk=pk)
    
    # Check if user has permission
    if request.user != booking.parent and request.user != booking.caregiver.user:
        messages.error(request, "You don't have permission to cancel this booking.")
        return redirect('bookings:list')
    
    if booking.status in ['pending', 'confirmed']:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
    else:
        messages.error(request, f'Cannot cancel booking with status: {booking.status}')
    
    return redirect('bookings:detail', pk=booking.id)