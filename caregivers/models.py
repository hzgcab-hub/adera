from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from accounts.models import User

class CaregiverProfile(models.Model):
    EXPERIENCE_LEVELS = (
        ('beginner', 'Beginner (0-1 year)'),
        ('intermediate', 'Intermediate (1-3 years)'),
        ('experienced', 'Experienced (3-5 years)'),
        ('expert', 'Expert (5+ years)'),
    )
    
    EDUCATION_LEVELS = (
        ('highschool', 'High School'),
        ('certificate', 'Certificate'),
        ('diploma', 'Diploma'),
        ('degree', 'Bachelor Degree'),
        ('masters', 'Masters Degree'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='caregiver_profile')
    title = models.CharField(max_length=200, help_text="e.g., Experienced Childcare Provider")
    bio = models.TextField(max_length=1000)
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVELS)
    years_experience = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(50)])
    education = models.CharField(max_length=20, choices=EDUCATION_LEVELS)
    certifications = models.TextField(blank=True, help_text="List any relevant certifications")
    
    # Service details
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, help_text="in ETB")
    max_children = models.IntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(10)])
    age_groups = models.CharField(max_length=200, help_text="e.g., Infants, Toddlers, Preschool")
    services_offered = models.TextField(help_text="List services like: feeding, bathing, tutoring, etc.")
    
    # Availability
    available_weekdays = models.CharField(max_length=100, help_text="e.g., Mon, Tue, Wed, Thu, Fri")
    available_weekends = models.BooleanField(default=True)
    available_holidays = models.BooleanField(default=False)
    available_overnight = models.BooleanField(default=False)
    
    # Location
    city = models.CharField(max_length=100, default="Addis Ababa")
    sub_city = models.CharField(max_length=100, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    service_area_km = models.IntegerField(default=5, help_text="How far they're willing to travel")
    
    # Verification
    id_verified = models.BooleanField(default=False)
    background_check_passed = models.BooleanField(default=False)
    training_completed = models.BooleanField(default=False)
    
    # Stats
    total_bookings = models.IntegerField(default=0)
    average_rating = models.FloatField(default=0.0)
    review_count = models.IntegerField(default=0)
    
    # Status
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.hourly_rate} ETB/hr"
    
    class Meta:
        db_table = 'caregiver_profiles'

class CaregiverDocument(models.Model):
    DOCUMENT_TYPES = (
        ('id_card', 'National ID/Passport'),
        ('certificate', 'Training Certificate'),
        ('degree', 'Educational Degree'),
        ('reference', 'Reference Letter'),
        ('police', 'Police Clearance'),
    )
    
    caregiver = models.ForeignKey(CaregiverProfile, on_delete=models.CASCADE, related_name='documents')
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES)
    document = models.FileField(upload_to='caregiver_documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    verified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.caregiver.user.get_full_name()} - {self.get_document_type_display()}"

class CaregiverAvailability(models.Model):
    caregiver = models.ForeignKey(CaregiverProfile, on_delete=models.CASCADE, related_name='availabilities')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_booked = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['caregiver', 'date', 'start_time']
        verbose_name_plural = "Availabilities"
    
    def __str__(self):
        return f"{self.caregiver.user.get_full_name()} - {self.date}"
