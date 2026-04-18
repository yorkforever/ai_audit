from django.contrib import admin

from .models import StandardLine


@admin.register(StandardLine)
class StandardLineAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'accounting_standard', 'category', 'display_order', 'is_active']
    list_filter = ['accounting_standard', 'category', 'is_active']
    search_fields = ['code', 'name', 'name_en']
    ordering = ['accounting_standard', 'display_order']
    list_per_page = 50
