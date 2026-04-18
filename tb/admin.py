from django.contrib import admin

from .models import ImportBatch, TBLine


class TBLineInline(admin.TabularInline):
    model = TBLine
    extra = 0
    fields = [
        'client_account_code', 'client_account_name', 'account_level',
        'closing_balance', 'standard_line', 'mapping_color',
    ]
    readonly_fields = fields
    show_change_link = False
    max_num = 20
    can_delete = False


@admin.register(ImportBatch)
class ImportBatchAdmin(admin.ModelAdmin):
    list_display = [
        'engagement', 'original_filename', 'status', 'source_software',
        'is_active', 'created_at',
    ]
    list_filter = ['status', 'is_active', 'source_software']
    search_fields = ['engagement__engagement_no', 'original_filename']
    ordering = ['-created_at']
    list_per_page = 30
    readonly_fields = [
        'file_hash', 'parsing_result',
        'created_at', 'updated_at', 'created_by', 'updated_by', 'version',
    ]
    inlines = [TBLineInline]


@admin.register(TBLine)
class TBLineAdmin(admin.ModelAdmin):
    list_display = [
        'import_batch', 'client_account_code', 'client_account_name',
        'account_level', 'closing_balance',
        'standard_line', 'mapping_source', 'mapping_color',
    ]
    list_filter = ['account_level', 'mapping_source', 'mapping_color']
    search_fields = [
        'client_account_code', 'client_account_name',
        'import_batch__engagement__engagement_no',
    ]
    list_per_page = 50
    raw_id_fields = ['parent', 'standard_line', 'import_batch']
