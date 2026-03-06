from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CaregiverProfile
from accounts.models import User

def caregiver_list(request):
    """List all caregivers"""
    # Get all active caregivers
    caregivers = CaregiverProfile.objects.filter(is_active=True)
    
    # Search functionality
    query = request.GET.get('q')
    if query:
        caregivers = caregivers.filter(
            user__first_name__icontains=query
        ) | caregivers.filter(
            user__last_name__icontains=query
        ) | caregivers.filter(
            city__icontains=query
        )
    
    # Filter by hourly rate
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        caregivers = caregivers.filter(hourly_rate__gte=min_price)
    if max_price:
        caregivers = caregivers.filter(hourly_rate__lte=max_price)
    
    context = {
        'caregivers': caregivers,
        'total_count': caregivers.count()
    }
    return render(request, 'caregivers/list.html', context)

def caregiver_detail(request, pk):
    """Show caregiver details"""
    caregiver = get_object_or_404(CaregiverProfile, pk=pk, is_active=True)
    context = {
        'caregiver': caregiver
    }
    return render(request, 'caregivers/detail.html', context)

@login_required
def create_profile(request):
    """Create caregiver profile"""
    # Check if user already has a caregiver profile
    if hasattr(request.user, 'caregiver_profile'):
        messages.warning(request, 'You already have a caregiver profile!')
        return redirect('caregivers:dashboard')
    
    if request.method == 'POST':
        # Here we'll add form processing later
        messages.success(request, 'Profile created successfully!')
        return redirect('caregivers:dashboard')
    
    return render(request, 'caregivers/create_profile.html')

@login_required
def edit_profile(request):
    """Edit caregiver profile"""
    # Get or create caregiver profile
    try:
        profile = request.user.caregiver_profile
    except:
        messages.error(request, 'You need to create a profile first!')
        return redirect('caregivers:create')
    
    if request.method == 'POST':
        # Here we'll add form processing later
        messages.success(request, 'Profile updated successfully!')
        return redirect('caregivers:dashboard')
    
    context = {
        'profile': profile
    }
    return render(request, 'caregivers/edit_profile.html', context)

@login_required
def dashboard(request):
    """Caregiver dashboard"""
    try:
        profile = request.user.caregiver_profile
        recent_bookings = profile.bookings.all()[:5]
    except:
        profile = None
        recent_bookings = []
    
    context = {
        'profile': profile,
        'recent_bookings': recent_bookings
    }
    return render(request, 'caregivers/dashboard.html', context)