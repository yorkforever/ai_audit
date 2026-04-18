"""
TB 导入批次与明细。

模型关系:
  ImportBatch (导入批次, 一个项目最多一个 is_active=True)
    └── TBLine (科目明细行)

MVP 业务规则:
  - 每个项目仅一个 is_active=True 的批次
  - 重新上传时，旧批次置为 is_active=False, status=SUPERSEDED
"""
from django.db import models

from core.models import BaseModel
from engagements.models import Engagement
from standards.models import StandardLine


class ImportBatch(BaseModel):
    """TB 导入批次。"""

    STATUS_CHOICES = [
        ('PARSING', '解析中'),
        ('READY_FOR_REVIEW', '待审核'),
        ('SAVED', '已入库'),
        ('SUPERSEDED', '已被覆盖'),
    ]

    engagement = models.ForeignKey(
        Engagement, on_delete=models.CASCADE, related_name='import_batches',
        verbose_name='所属项目',
    )
    original_filename = models.CharField(max_length=255, verbose_name='原始文件名')
    file_path = models.CharField(
        max_length=512, verbose_name='文件路径',
        help_text='MEDIA_ROOT 相对路径',
    )
    file_hash = models.CharField(
        max_length=64, blank=True, default='', verbose_name='文件哈希',
    )
    status = models.CharField(
        max_length=32, choices=STATUS_CHOICES, default='PARSING',
        verbose_name='批次状态',
    )
    source_software = models.CharField(
        max_length=32, blank=True, default='',
        verbose_name='来源财务软件',
        help_text='识别到的财务软件: Kingdee / Yonyou / SAP / ...',
    )
    parsing_result = models.JSONField(
        default=dict, blank=True, verbose_name='解析诊断信息',
    )
    is_active = models.BooleanField(
        default=True, verbose_name='是否活跃',
        help_text='每个项目仅一个 is_active=True',
    )

    class Meta:
        verbose_name = '导入批次'
        verbose_name_plural = 'TB 导入批次'
        constraints = [
            models.UniqueConstraint(
                fields=['engagement'],
                condition=models.Q(is_active=True),
                name='uq_engagement_active_batch',
            ),
        ]
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.engagement.engagement_no} - {self.original_filename}'


class TBLine(BaseModel):
    """TB 科目明细行。"""

    MAPPING_SOURCE_CHOICES = [
        ('HIST', '历史记忆'),
        ('KEYWORD', '关键词'),
        ('PREFIX', '编码前缀'),
        ('MANUAL', '人工'),
    ]
    MAPPING_COLOR_CHOICES = [
        ('BLUE', '蓝色 (历史记忆)'),
        ('GREEN', '绿色 (自动识别)'),
        ('YELLOW', '黄色 (未映射)'),
        ('ORANGE', '橙色 (一对多疑似)'),
    ]

    import_batch = models.ForeignKey(
        ImportBatch, on_delete=models.CASCADE, related_name='tb_lines',
        verbose_name='所属批次',
    )

    # 客户原始科目
    client_account_code = models.CharField(
        max_length=64, db_index=True, verbose_name='客户科目编码',
    )
    client_account_name = models.CharField(max_length=255, verbose_name='客户科目名称')
    account_level = models.PositiveSmallIntegerField(verbose_name='科目层级')
    parent = models.ForeignKey(
        'self', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='children',
        verbose_name='上级科目',
    )

    # 金额（MVP 阶段统一 2 位小数）
    opening_balance = models.DecimalField(
        max_digits=18, decimal_places=2, default=0, verbose_name='期初余额',
    )
    period_debit = models.DecimalField(
        max_digits=18, decimal_places=2, default=0, verbose_name='本期借方',
    )
    period_credit = models.DecimalField(
        max_digits=18, decimal_places=2, default=0, verbose_name='本期贷方',
    )
    closing_balance = models.DecimalField(
        max_digits=18, decimal_places=2, default=0, verbose_name='期末余额',
    )

    # 映射
    standard_line = models.ForeignKey(
        StandardLine, on_delete=models.PROTECT,
        null=True, blank=True, related_name='mapped_tb_lines',
        verbose_name='标准科目',
    )
    mapping_source = models.CharField(
        max_length=16, choices=MAPPING_SOURCE_CHOICES,
        blank=True, default='', verbose_name='映射来源',
    )
    mapping_color = models.CharField(
        max_length=8, choices=MAPPING_COLOR_CHOICES,
        blank=True, default='', verbose_name='颜色标识',
    )

    class Meta:
        verbose_name = 'TB 明细行'
        verbose_name_plural = 'TB 明细行'
        indexes = [
            models.Index(fields=['import_batch', 'client_account_code']),
        ]
        ordering = ['account_level', 'client_account_code']

    def __str__(self) -> str:
        return f'[{self.client_account_code}] {self.client_account_name}'
