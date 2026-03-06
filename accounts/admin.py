from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'user_type', 'phone_verified')
    list_filter = ('user_type', 'id_verified', 'phone_verified')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('user_type', 'phone_number', 'gender', 'date_of_birth', 
                      'profile_picture', 'city', 'sub_city', 'woreda',
                      'id_verified', 'phone_verified', 'email_verified'),
        }),
    )

admin.site.register(User, CustomUserAdmin)