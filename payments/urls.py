from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('process/<int:booking_id>/', views.process_payment, name='process'),
    path('success/<int:booking_id>/', views.payment_success, name='success'),
    path('cancel/<int:booking_id>/', views.payment_cancel, name='cancel'),
    path('webhook/chapa/', views.chapa_webhook, name='chapa_webhook'),
]