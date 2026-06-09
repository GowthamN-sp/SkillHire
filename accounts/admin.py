from django.contrib import admin

# Register your models here.
# accounts/admin.py

from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display  = ['user', 'user_type', 'location', 'phone', 'created_at']
    list_filter   = ['user_type']
    search_fields = ['user__username', 'user__email', 'location']
    readonly_fields = ['created_at']