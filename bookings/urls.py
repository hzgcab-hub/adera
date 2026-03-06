from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('', views.booking_list, name='list'),
    path('create/', views.create_booking, name='create'),
    path('<int:pk>/', views.booking_detail, name='detail'),
    path('<int:pk>/track/', views.track_booking, name='track'),
    path('<int:pk>/cancel/', views.cancel_booking, name='cancel'),
]