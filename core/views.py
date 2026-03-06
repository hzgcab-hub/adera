from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def home(request):
    """Home page view"""
    return render(request, 'home.html')

def about(request):
    """About page view"""
    return render(request, 'about.html')

def contact(request):
    """Contact page view"""
    return render(request, 'contact.html')

@login_required
def dashboard(request):
    """User dashboard based on user type"""
    user = request.user
    
    # Check user type and render appropriate dashboard
    if hasattr(user, 'user_type'):
        if user.user_type == 'parent':
            return render(request, 'accounts/parent_dashboard.html')
        elif user.user_type == 'caregiver':
            return render(request, 'accounts/caregiver_dashboard.html')
    
    # Default dashboard
    return render(request, 'accounts/dashboard.html')