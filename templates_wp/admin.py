from django.contrib import admin

from .models import WorkingPaperTemplate, GeneratedWorkingPaper


@admin.register(WorkingPaperTemplate)
class WorkingPaperTemplateAdmin(admin.ModelAdmin):
    list_display = [
        'index_code', 'name', 'phase', 'accounting_standard',
        'standard_line', 'is_active', 'updated_at',
    ]
    list_filter = ['phase', 'accounting_standard', 'is_active']
    search_fields = ['index_code', 'name']
    ordering = ['index_code']
    list_per_page = 30
    readonly_fields = [
        'detected_slots',
        'created_at', 'updated_at', 'created_by', 'updated_by', 'version',
    ]


@admin.register(GeneratedWorkingPaper)
class GeneratedWorkingPaperAdmin(admin.ModelAdmin):
    list_display = [
        'engagement', 'template', 'status',
        'returned_by_name', 'returned_at', 'created_at',
    ]
    list_filter = ['status']
    search_fields = [
        'engagement__engagement_no', 'template__index_code',
        'returned_by_name',
    ]
    ordering = ['-created_at']
    list_per_page = 30
    raw_id_fields = ['engagement', 'template']
    readonly_fields = [
        'filled_slots',
        'created_at', 'updated_at', 'created_by', 'updated_by', 'version',
    ]
