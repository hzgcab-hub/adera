from django import forms
from .models import Booking
from caregivers.models import CaregiverProfile

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['service_date', 'start_time', 'end_time', 'number_of_children', 
                 'children_ages', 'special_needs', 'location_address']
    
    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        service_date = cleaned_data.get('service_date')
        
        if start_time and end_time:
            # Calculate total hours
            start_hours = start_time.hour + start_time.minute / 60
            end_hours = end_time.hour + end_time.minute / 60
            total_hours = end_hours - start_hours
            
            if total_hours <= 0:
                raise forms.ValidationError("End time must be after start time")
            
            if total_hours > 12:
                raise forms.ValidationError("Booking cannot exceed 12 hours")
        
        return cleaned_data