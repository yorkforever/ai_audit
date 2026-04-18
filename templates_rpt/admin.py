from django.contrib import admin

from .models import ReportTemplate, GeneratedReport


@admin.register(ReportTemplate)
class ReportTemplateAdmin(admin.ModelAdmin):
    list_display = ['name', 'accounting_standard', 'is_active', 'updated_at']
    list_filter = ['accounting_standard', 'is_active']
    search_fields = ['name']
    ordering = ['name']
    list_per_page = 30
    readonly_fields = [
        'detected_slots',
        'created_at', 'updated_at', 'created_by', 'updated_by', 'version',
    ]


@admin.register(GeneratedReport)
class GeneratedReportAdmin(admin.ModelAdmin):
    list_display = ['engagement', 'template', 'created_at']
    search_fields = ['engagement__engagement_no', 'template__name']
    ordering = ['-created_at']
    list_per_page = 30
    raw_id_fields = ['engagement', 'template']
    readonly_fields = [
        'filled_slots',
        'created_at', 'updated_at', 'created_by', 'updated_by', 'version',
    ]
