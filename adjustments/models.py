"""
审计调整分录。

两种类型:
  AJE (Audit Journal Entry): 审计调整，调客户账，借贷方指向 TBLine
  RJE (Reclassification Journal Entry): 重分类，调披露不调账，借贷方指向 StandardLine

来源:
  MANUAL: PM 手工录入
  EXTRACTED: 从回传底稿的"标准化调整分录区"自动提取

状态机:
  DRAFT -> EFFECTIVE (PM 审核生效)
  EFFECTIVE -> VOIDED (作废)
"""
from django.db import models

from core.models import BaseModel
from engagements.models import Engagement
from standards.models import StandardLine
from tb.models import TBLine


class AdjustmentEntry(BaseModel):
    """审计调整分录 (AJE / RJE)。"""

    ENTRY_TYPE_CHOICES = [
        ('AJE', '审计调整'),
        ('RJE', '重分类'),
    ]
    STATUS_CHOICES = [
        ('DRAFT', '草稿'),
        ('EFFECTIVE', '生效'),
        ('VOIDED', '作废'),
    ]
    SOURCE_CHOICES = [
        ('MANUAL', '人工录入'),
        ('EXTRACTED', '从底稿提取'),
    ]
    ADJUSTMENT_NATURE_CHOICES = [
        ('CURRENT_PERIOD', '当期调整'),
        ('OPENING_BALANCE', '期初调整'),
        ('RESTATEMENT', '追溯重述'),
    ]

    engagement = models.ForeignKey(
        Engagement, on_delete=models.CASCADE, related_name='adjustments',
        verbose_name='所属项目',
    )
    entry_type = models.CharField(
        max_length=8, choices=ENTRY_TYPE_CHOICES, verbose_name='调整类型',
    )
    sequence_no = models.PositiveIntegerField(
        verbose_name='序号', help_text='项目内的顺序号',
    )
    description = models.TextField(verbose_name='调整说明')

    # AJE 借贷方指向 TBLine（调客户账）
    debit_tbline = models.ForeignKey(
        TBLine, on_delete=models.PROTECT,
        null=True, blank=True, related_name='debit_ajes',
        verbose_name='借方 TB 科目',
    )
    credit_tbline = models.ForeignKey(
        TBLine, on_delete=models.PROTECT,
        null=True, blank=True, related_name='credit_ajes',
        verbose_name='贷方 TB 科目',
    )

    # RJE 借贷方指向 StandardLine（调披露不调账）
    debit_standard = models.ForeignKey(
        StandardLine, on_delete=models.PROTECT,
        null=True, blank=True, related_name='debit_rjes',
        verbose_name='借方标准科目',
    )
    credit_standard = models.ForeignKey(
        StandardLine, on_delete=models.PROTECT,
        null=True, blank=True, related_name='credit_rjes',
        verbose_name='贷方标准科目',
    )

    amount = models.DecimalField(
        max_digits=18, decimal_places=2, verbose_name='金额',
    )
    status = models.CharField(
        max_length=16, choices=STATUS_CHOICES, default='DRAFT',
        verbose_name='状态',
    )
    source = models.CharField(
        max_length=16, choices=SOURCE_CHOICES, default='MANUAL',
        verbose_name='来源',
    )
    adjustment_nature = models.CharField(
        max_length=32, choices=ADJUSTMENT_NATURE_CHOICES,
        default='CURRENT_PERIOD', verbose_name='调整性质',
    )

    # 来源关联
    extracted_from = models.ForeignKey(
        'templates_wp.GeneratedWorkingPaper', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='extracted_ajes',
        verbose_name='提取自底稿',
    )

    # V2 预留：跨期滚调
    rolled_from = models.ForeignKey(
        'self', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='rolled_to',
        verbose_name='由上期滚入',
        help_text='V2 预留：跨期滚调链条，MVP 不使用',
    )

    class Meta:
        verbose_name = '调整分录'
        verbose_name_plural = '调整分录'
        unique_together = [('engagement', 'sequence_no')]
        ordering = ['engagement', 'sequence_no']

    def __str__(self) -> str:
        return (
            f'{self.engagement.engagement_no} - '
            f'{self.get_entry_type_display()}{self.sequence_no}'
        )
