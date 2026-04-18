from django.contrib import admin

from .models import AdjustmentEntry


@admin.register(AdjustmentEntry)
class AdjustmentEntryAdmin(admin.ModelAdmin):
    list_display = [
        'engagement', 'sequence_no', 'entry_type', 'amount',
        'status', 'source', 'adjustment_nature', 'created_at',
    ]
    list_filter = [
        'entry_type', 'status', 'source', 'adjustment_nature',
    ]
    search_fields = [
        'engagement__engagement_no', 'description',
    ]
    ordering = ['engagement', 'sequence_no']
    list_per_page = 50
    raw_id_fields = [
        'engagement', 'debit_tbline', 'credit_tbline',
        'debit_standard', 'credit_standard',
        'extracted_from', 'rolled_from',
    ]
    readonly_fields = [
        'created_at', 'updated_at', 'created_by', 'updated_by', 'version',
    ]
    fieldsets = [
        ('基本信息', {
            'fields': [
                'engagement', 'entry_type', 'sequence_no',
                'description', 'amount',
                'status', 'source', 'adjustment_nature',
            ],
        }),
        ('借贷方 (AJE 用 TB 科目；RJE 用标准科目)', {
            'fields': [
                'debit_tbline', 'credit_tbline',
                'debit_standard', 'credit_standard',
            ],
        }),
        ('来源关联', {
            'fields': ['extracted_from', 'rolled_from'],
            'classes': ['collapse'],
        }),
        ('审计字段', {
            'fields': ['created_at', 'updated_at', 'created_by', 'updated_by', 'version'],
            'classes': ['collapse'],
        }),
    ]
