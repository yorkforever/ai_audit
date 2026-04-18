from django.contrib import admin

from .models import Client


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['identifier', 'legal_name', 'identifier_type', 'created_at']
    list_filter = ['identifier_type']
    search_fields = ['identifier', 'legal_name', 'legacy_identifier']
    ordering = ['-created_at']
    list_per_page = 30
    readonly_fields = ['created_at', 'updated_at', 'created_by', 'updated_by', 'version']
