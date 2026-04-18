from django.contrib import admin

from .models import VoucherUploadBatch, VoucherLine


@admin.register(VoucherUploadBatch)
class VoucherUploadBatchAdmin(admin.ModelAdmin):
    list_display = [
        'engagement', 'original_filename', 'scope_description',
        'row_count', 'created_at',
    ]
    search_fields = [
        'engagement__engagement_no', 'original_filename', 'scope_description',
    ]
    ordering = ['-created_at']
    list_per_page = 30


@admin.register(VoucherLine)
class VoucherLineAdmin(admin.ModelAdmin):
    list_display = [
        'voucher_date', 'voucher_no', 'account_code', 'account_path',
        'counterparty', 'debit_amount', 'credit_amount',
    ]
    list_filter = ['voucher_date']
    search_fields = [
        'voucher_no', 'account_code', 'account_path',
        'counterparty', 'summary',
    ]
    ordering = ['-voucher_date', 'voucher_no']
    list_per_page = 100
    raw_id_fields = ['engagement', 'upload_batch']
