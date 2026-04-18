from django.contrib import admin

from .models import Engagement, EngagementCard, RelatedPartyEntry, MaterialityConfig


class EngagementCardInline(admin.TabularInline):
    model = EngagementCard
    extra = 0
    fields = ['card_type', 'is_completed']
    readonly_fields = ['card_type']
    show_change_link = True


class RelatedPartyEntryInline(admin.TabularInline):
    model = RelatedPartyEntry
    extra = 0
    fields = ['party_legal_name', 'relationship_type', 'shareholding_ratio', 'period_transaction_amount']


@admin.register(Engagement)
class EngagementAdmin(admin.ModelAdmin):
    list_display = [
        'engagement_no', 'snapshot_legal_name', 'accounting_year',
        'period_type', 'accounting_standard', 'project_manager',
        'archival_status', 'project_marker', 'created_at',
    ]
    list_filter = [
        'accounting_year', 'accounting_standard', 'project_nature',
        'archival_status', 'project_marker',
    ]
    search_fields = [
        'engagement_no', 'engagement_name',
        'snapshot_legal_name', 'client__legal_name',
    ]
    ordering = ['-accounting_year', '-created_at']
    list_per_page = 30
    readonly_fields = [
        'snapshot_legal_name', 'created_at', 'updated_at',
        'created_by', 'updated_by', 'version',
    ]
    inlines = [EngagementCardInline, RelatedPartyEntryInline]
    fieldsets = [
        ('基本信息', {
            'fields': ['engagement_no', 'engagement_name', 'client', 'snapshot_legal_name'],
        }),
        ('期间', {
            'fields': ['accounting_year', 'period_type', 'period_start', 'period_end'],
        }),
        ('业务属性', {
            'fields': ['accounting_standard', 'project_nature', 'project_marker'],
        }),
        ('人员配置', {
            'fields': [
                'project_manager', 'project_partner', 'senior_manager',
                'eqr_partner', 'assistants',
            ],
        }),
        ('跨期关联', {
            'fields': ['prior_engagement'],
        }),
        ('归档状态', {
            'fields': ['archival_status', 'archived_at', 'risk_tier'],
        }),
        ('外币 (V2 预留)', {
            'fields': ['functional_currency', 'translation_rate_source'],
            'classes': ['collapse'],
        }),
        ('审计字段', {
            'fields': ['created_at', 'updated_at', 'created_by', 'updated_by', 'version'],
            'classes': ['collapse'],
        }),
    ]


@admin.register(EngagementCard)
class EngagementCardAdmin(admin.ModelAdmin):
    list_display = ['engagement', 'card_type', 'is_completed', 'updated_at']
    list_filter = ['card_type', 'is_completed']
    search_fields = ['engagement__engagement_no']


@admin.register(RelatedPartyEntry)
class RelatedPartyEntryAdmin(admin.ModelAdmin):
    list_display = [
        'engagement', 'party_legal_name', 'relationship_type',
        'shareholding_ratio', 'period_transaction_amount',
    ]
    list_filter = ['relationship_type']
    search_fields = ['party_legal_name', 'engagement__engagement_no']


@admin.register(MaterialityConfig)
class MaterialityConfigAdmin(admin.ModelAdmin):
    list_display = [
        'engagement', 'benchmark_type', 'benchmark_value', 'percentage',
        'overall_materiality', 'performance_materiality',
    ]
    list_filter = ['benchmark_type']
    search_fields = ['engagement__engagement_no']
