from django.contrib import admin

from .models import AccountMapping


@admin.register(AccountMapping)
class AccountMappingAdmin(admin.ModelAdmin):
    list_display = [
        'client', 'accounting_standard', 'client_account_code',
        'last_client_account_name', 'standard_line',
        'mapping_source', 'confidence_score', 'last_used_at',
    ]
    list_filter = ['accounting_standard', 'mapping_source']
    search_fields = [
        'client__legal_name', 'client_account_code',
        'last_client_account_name', 'standard_line__code',
    ]
    ordering = ['-last_used_at']
    list_per_page = 50
    readonly_fields = [
        'created_at', 'updated_at', 'last_used_at',
        'created_by', 'updated_by', 'version',
    ]
