from django.urls import path
from . import views

app_name = 'caregivers'  # This is important!

urlpatterns = [
    path('', views.caregiver_list, name='list'),
    path('<int:pk>/', views.caregiver_detail, name='detail'),
    path('create/', views.create_profile, name='create'),
    path('edit/', views.edit_profile, name='edit'),
    path('dashboard/', views.dashboard, name='dashboard'),
]