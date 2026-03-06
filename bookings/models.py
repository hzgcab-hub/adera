from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from accounts.models import User
from caregivers.models import CaregiverProfile

class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending Approval'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('rejected', 'Rejected'),
    )
    
    parent = models.ForeignKey(User, on_delete=models.CASCADE, related_name='parent_bookings')
    caregiver = models.ForeignKey(CaregiverProfile, on_delete=models.CASCADE, related_name='bookings')
    
    # Booking details
    booking_date = models.DateTimeField(auto_now_add=True)
    service_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    total_hours = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0.5)])
    
    # Children details
    number_of_children = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    children_ages = models.CharField(max_length=100, help_text="e.g., 2 years, 4 years")
    special_needs = models.TextField(blank=True, help_text="Any special needs or instructions")
    
    # Location
    location_address = models.TextField()
    location_lat = models.FloatField(null=True, blank=True)
    location_lng = models.FloatField(null=True, blank=True)
    
    # Pricing
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    service_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Payment
    payment_status = models.CharField(max_length=20, default='pending', choices=(
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('refunded', 'Refunded'),
        ('failed', 'Failed'),
    ))
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Tracking
    caregiver_arrived_at = models.DateTimeField(null=True, blank=True)
    caregiver_departed_at = models.DateTimeField(null=True, blank=True)
    parent_rating_submitted = models.BooleanField(default=False)
    
    # Transaction reference for payment
    transaction_ref = models.CharField(max_length=100, blank=True, null=True, help_text="Payment transaction reference")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Booking #{self.id} - {self.parent.get_full_name()} with {self.caregiver.user.get_full_name()}"
    
    def save(self, *args, **kwargs):
        if not self.pk:  # New booking
            from decimal import Decimal
            self.hourly_rate = self.caregiver.hourly_rate
            total_hours_decimal = Decimal(str(self.total_hours))
            self.subtotal = total_hours_decimal * self.hourly_rate
            self.service_fee = self.subtotal * Decimal('0.20')  # 20% commission
            self.total_amount = self.subtotal + self.service_fee
        super().save(*args, **kwargs)
    
    class Meta:
        db_table = 'bookings'
        ordering = ['-booking_date']