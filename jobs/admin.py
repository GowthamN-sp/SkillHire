from django.contrib import admin

# Register your models here.
# jobs/admin.py

from django.contrib import admin
from .models import Job, Application


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display  = ['title', 'category', 'location', 'salary', 'user', 'created_at']
    list_filter   = ['category']
    search_fields = ['title', 'location', 'user__username']
    readonly_fields = ['created_at']


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display  = ['applicant', 'job', 'status', 'applied_at']
    list_filter   = ['status']
    search_fields = ['applicant__username', 'job__title']
    readonly_fields = ['applied_at', 'updated_at']
    list_editable = ['status']