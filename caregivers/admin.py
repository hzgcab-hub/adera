from django.contrib import admin
from .models import CaregiverProfile, CaregiverDocument, CaregiverAvailability

@admin.register(CaregiverProfile)
class CaregiverProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'hourly_rate', 'years_experience', 'is_active', 'average_rating')
    list_filter = ('is_active', 'experience_level', 'education', 'id_verified')
    search_fields = ('user__first_name', 'user__last_name', 'user__email')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(CaregiverDocument)
class CaregiverDocumentAdmin(admin.ModelAdmin):
    list_display = ('caregiver', 'document_type', 'uploaded_at', 'verified')
    list_filter = ('document_type', 'verified')

@admin.register(CaregiverAvailability)
class CaregiverAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('caregiver', 'date', 'start_time', 'end_time', 'is_booked')
    list_filter = ('is_booked', 'date')
