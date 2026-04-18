from django.contrib import admin

from .models import PersonPool


@admin.register(PersonPool)
class PersonPoolAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'name', 'phone', 'email', 'is_pm', 'is_active']
    list_filter = ['is_pm', 'is_active']
    search_fields = ['employee_id', 'name', 'phone', 'email']
    ordering = ['employee_id']
    list_per_page = 50
    readonly_fields = ['created_at', 'updated_at', 'created_by', 'updated_by', 'version']
