from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def review_list(request):
    """List all reviews"""
    return render(request, 'reviews/list.html')

@login_required
def create_review(request):
    """Create new review"""
    return render(request, 'reviews/create.html')