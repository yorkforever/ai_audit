"""
审计项目及风险评估卡片。

模型关系:
  Engagement (主表)
    ├── EngagementCard (多对一, 通过 card_type 区分卡片一/二/三/四/六)
    ├── RelatedPartyEntry (一对多, 卡片五的结构化存储)
    └── MaterialityConfig (一对一, 卡片六的专用表)

MVP 阶段设计说明:
  - 卡片一/二/三/四/六的字段放进 EngagementCard.content JSON
  - 卡片五因为是明细列表，独立成 RelatedPartyEntry 表
  - 卡片六因为涉及计算字段，独立成 MaterialityConfig 表
"""
from django.db import models

from clients.models import Client
from core.models import BaseModel
from persons.models import PersonPool


class Engagement(BaseModel):
    """审计项目主表。"""

    PERIOD_TYPE_CHOICES = [
        ('ANNUAL', '年度审计'),
        ('SEMIANNUAL', '半年度审阅'),
        ('QUARTERLY', '季度审阅'),
        ('MONTHLY', '月度审阅'),
        ('SPECIAL', '特殊期间'),
    ]
    ACCOUNTING_STANDARD_CHOICES = [
        ('CAS', '企业会计准则'),
        ('SME', '小企业会计准则'),
    ]
    PROJECT_NATURE_CHOICES = [
        ('AUDIT', '审计'),
        ('REVIEW', '审阅'),
        ('SPECIAL_ATTESTATION', '专项鉴证'),
        ('NET_ASSET_ATTESTATION', '净资产鉴证'),
        ('OTHER', '其他'),
    ]
    ARCHIVAL_STATUS_CHOICES = [
        ('DRAFT', '在途'),
        ('REVIEW', '复核中'),
        ('ARCHIVED', '已归档'),
    ]
    PROJECT_MARKER_CHOICES = [
        ('OFFICIAL', '正式'),
        ('TRIAL', '试用'),
        ('DEMO', '演示'),
        ('TRAINING', '培训'),
    ]
    RISK_TIER_CHOICES = [
        ('STANDARD', '标准风险'),
        ('ELEVATED', '较高风险'),
        ('HIGH', '高风险'),
    ]

    # ----- 客户与快照 -----
    client = models.ForeignKey(
        Client, on_delete=models.PROTECT, related_name='engagements',
        verbose_name='客户',
    )
    snapshot_legal_name = models.CharField(
        max_length=255, editable=False,
        verbose_name='建档时客户法定名称快照',
        help_text='项目创建时锁定的客户名称，永久不变',
    )

    # ----- 期间 -----
    accounting_year = models.IntegerField(db_index=True, verbose_name='会计年度')
    period_type = models.CharField(
        max_length=16, choices=PERIOD_TYPE_CHOICES, default='ANNUAL',
        verbose_name='期间类型',
    )
    period_start = models.DateField(verbose_name='期间起始日')
    period_end = models.DateField(verbose_name='期间终止日')

    # ----- 业务属性 -----
    accounting_standard = models.CharField(
        max_length=16, choices=ACCOUNTING_STANDARD_CHOICES, default='CAS',
        verbose_name='会计制度',
    )
    project_nature = models.CharField(
        max_length=32, choices=PROJECT_NATURE_CHOICES, default='AUDIT',
        verbose_name='项目性质',
    )

    # ----- 编号与命名 -----
    engagement_no = models.CharField(
        max_length=32, unique=True, db_index=True, verbose_name='项目编号',
    )
    engagement_name = models.CharField(max_length=512, verbose_name='项目名称')

    # ----- 人员 (MVP 阶段使用 project_manager；其余为预留) -----
    project_manager = models.ForeignKey(
        PersonPool, on_delete=models.PROTECT,
        related_name='managed_engagements',
        verbose_name='项目经理',
    )
    project_partner = models.ForeignKey(
        PersonPool, on_delete=models.PROTECT,
        related_name='partnered_engagements',
        null=True, blank=True, verbose_name='项目合伙人',
    )
    senior_manager = models.ForeignKey(
        PersonPool, on_delete=models.PROTECT,
        related_name='senior_managed_engagements',
        null=True, blank=True, verbose_name='高级经理',
    )
    eqr_partner = models.ForeignKey(
        PersonPool, on_delete=models.PROTECT,
        related_name='eqr_engagements',
        null=True, blank=True, verbose_name='质控合伙人 (EQR)',
        help_text='V2 预留，MVP 不使用',
    )
    assistants = models.ManyToManyField(
        PersonPool, related_name='assisted_engagements',
        blank=True, verbose_name='审计助理',
    )

    # ----- 跨期关联 -----
    prior_engagement = models.ForeignKey(
        'self', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='subsequent_engagements',
        verbose_name='上期项目',
        help_text='指向同客户的上期项目，支撑期初数对账',
    )

    # ----- 归档与标记 (MVP 阶段 archival_status 保留 DRAFT) -----
    archival_status = models.CharField(
        max_length=16, choices=ARCHIVAL_STATUS_CHOICES, default='DRAFT',
        verbose_name='归档状态',
    )
    archived_at = models.DateTimeField(null=True, blank=True, verbose_name='归档时间')
    project_marker = models.CharField(
        max_length=16, choices=PROJECT_MARKER_CHOICES, default='OFFICIAL',
        verbose_name='项目标记',
    )
    risk_tier = models.CharField(
        max_length=16, choices=RISK_TIER_CHOICES, default='STANDARD',
        verbose_name='风险等级',
        help_text='V2 预留：高风险项目强制要求 EQR 签字',
    )

    # ----- 外币 (V2 预留) -----
    functional_currency = models.CharField(
        max_length=3, default='CNY', verbose_name='记账本位币',
    )
    translation_rate_source = models.CharField(
        max_length=64, blank=True, default='', verbose_name='汇率来源',
    )

    class Meta:
        verbose_name = '审计项目'
        verbose_name_plural = '审计项目'
        indexes = [
            models.Index(fields=['tenant_id', 'accounting_year']),
            models.Index(fields=['tenant_id', 'client', 'accounting_year']),
            models.Index(fields=['tenant_id', 'project_marker']),
        ]
        ordering = ['-accounting_year', '-created_at']

    def __str__(self) -> str:
        return self.engagement_no


class EngagementCard(BaseModel):
    """6 张风险评估卡片的统一存储。
    
    每张卡片一条记录，content 字段存 JSON 格式的填写内容。
    卡片五 (关联方) 单独使用 RelatedPartyEntry 表。
    卡片六 (重要性水平) 单独使用 MaterialityConfig 表。
    """

    CARD_TYPE_CHOICES = [
        ('CARD1_OVERVIEW', '卡片一：项目概况与风险定性'),
        ('CARD2_TEAM', '卡片二：项目组、时间与独立性'),
        ('CARD3_AGREEMENT', '卡片三：业务约定与特殊考虑'),
        ('CARD4_PROFILE', '卡片四：企业画像与工商快照'),
        # 卡片五用 RelatedPartyEntry 独立表
        ('CARD6_MATERIALITY', '卡片六：重要性水平设定'),
    ]

    engagement = models.ForeignKey(
        Engagement, on_delete=models.CASCADE, related_name='cards',
        verbose_name='所属项目',
    )
    card_type = models.CharField(
        max_length=32, choices=CARD_TYPE_CHOICES, verbose_name='卡片类型',
    )
    content = models.JSONField(
        default=dict, blank=True, verbose_name='卡片内容',
        help_text='各卡片字段的 JSON 存储，结构见 MVP 清单 §4',
    )
    is_completed = models.BooleanField(default=False, verbose_name='是否完成填写')

    class Meta:
        verbose_name = '风险评估卡片'
        verbose_name_plural = '风险评估卡片'
        constraints = [
            models.UniqueConstraint(
                fields=['engagement', 'card_type'],
                name='uq_engagement_card_type',
            ),
        ]
        ordering = ['engagement', 'card_type']

    def __str__(self) -> str:
        return f'{self.engagement.engagement_no} - {self.get_card_type_display()}'


class RelatedPartyEntry(BaseModel):
    """卡片五：关联方条目。
    
    每个关联方一条记录，支持按关系类型聚合。
    用于独立性评估与附注披露。
    """

    RELATIONSHIP_CHOICES = [
        ('ULTIMATE_CONTROLLER', '最终控制方'),
        ('PARENT', '母公司'),
        ('SUBSIDIARY', '子公司'),
        ('SIBLING', '兄弟公司'),
        ('ASSOCIATE', '联营/合营'),
        ('KEY_MANAGEMENT', '关键管理人员'),
        ('OTHER_RELATED', '其他关联方'),
    ]

    engagement = models.ForeignKey(
        Engagement, on_delete=models.CASCADE, related_name='related_parties',
        verbose_name='所属项目',
    )
    party_legal_name = models.CharField(max_length=255, verbose_name='关联方法定全称')
    party_identifier = models.CharField(
        max_length=64, blank=True, default='',
        verbose_name='关联方标识编号',
        help_text='USCC 或其他标识（可选）',
    )
    relationship_type = models.CharField(
        max_length=32, choices=RELATIONSHIP_CHOICES, verbose_name='关系类型',
    )
    shareholding_ratio = models.DecimalField(
        max_digits=5, decimal_places=4, null=True, blank=True,
        verbose_name='持股比例',
        help_text='0-1 之间，如 0.6000 表示 60%',
    )
    period_transaction_amount = models.DecimalField(
        max_digits=18, decimal_places=2, null=True, blank=True,
        verbose_name='本期交易金额',
    )
    notes = models.TextField(blank=True, default='', verbose_name='备注')

    class Meta:
        verbose_name = '关联方'
        verbose_name_plural = '关联方清单'
        indexes = [
            models.Index(fields=['engagement', 'relationship_type']),
        ]

    def __str__(self) -> str:
        return f'{self.party_legal_name} ({self.get_relationship_type_display()})'


class MaterialityConfig(BaseModel):
    """卡片六：重要性水平设定。
    
    每个项目一条记录。
    自动计算字段（overall_materiality 等）在保存前由 service 层计算。
    """

    BENCHMARK_CHOICES = [
        ('NET_ASSET', '净资产'),
        ('REVENUE', '营业收入'),
        ('PROFIT_TOTAL', '利润总额'),
        ('PROFIT_BEFORE_TAX', '税前利润'),
        ('TOTAL_ASSET', '资产总额'),
        ('OTHER', '其他'),
    ]

    engagement = models.OneToOneField(
        Engagement, on_delete=models.CASCADE, related_name='materiality',
        verbose_name='所属项目',
    )
    benchmark_type = models.CharField(
        max_length=32, choices=BENCHMARK_CHOICES, verbose_name='基准类型',
    )
    benchmark_value = models.DecimalField(
        max_digits=18, decimal_places=2, verbose_name='基准金额',
    )
    percentage = models.DecimalField(
        max_digits=5, decimal_places=4, verbose_name='百分比',
        help_text='如 0.01 表示 1%',
    )
    overall_materiality = models.DecimalField(
        max_digits=18, decimal_places=2, verbose_name='总体重要性',
        help_text='= benchmark_value × percentage',
    )
    performance_materiality_ratio = models.DecimalField(
        max_digits=5, decimal_places=4, default=0.75,
        verbose_name='执行重要性比例', help_text='通常 0.5-0.75',
    )
    performance_materiality = models.DecimalField(
        max_digits=18, decimal_places=2, verbose_name='执行重要性',
        help_text='= overall_materiality × performance_materiality_ratio',
    )
    clearly_trivial_threshold = models.DecimalField(
        max_digits=18, decimal_places=2, verbose_name='明显微小错报阈值',
        help_text='默认 overall_materiality × 5%',
    )
    justification = models.TextField(verbose_name='选择基准的理由')

    class Meta:
        verbose_name = '重要性水平'
        verbose_name_plural = '重要性水平'

    def __str__(self) -> str:
        return f'{self.engagement.engagement_no} - 重要性'
