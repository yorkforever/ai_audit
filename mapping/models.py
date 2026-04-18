"""
映射记忆：绑定 客户 + 会计准则 + 客户科目编码 到 标准科目。

这是跨年度映射记忆的核心表，每次 TB 映射审核通过后写入 / 更新。
"""
from django.db import models

from clients.models import Client
from core.models import BaseModel
from standards.models import StandardLine


class AccountMapping(BaseModel):
    """客户科目与标准科目的映射记忆。"""

    MAPPING_SOURCE_CHOICES = [
        ('RULE', '规则'),
        ('AI', 'AI'),
        ('MANUAL', '人工'),
    ]

    client = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name='mappings',
        verbose_name='客户',
    )
    accounting_standard = models.CharField(
        max_length=16, choices=StandardLine.ACCOUNTING_STANDARD_CHOICES,
        verbose_name='会计制度',
    )
    client_account_code = models.CharField(max_length=64, verbose_name='客户科目编码')
    last_client_account_name = models.CharField(
        max_length=255, verbose_name='最近一次客户科目名',
        help_text='用于跨期记忆时的相对编辑距离校验',
    )
    standard_line = models.ForeignKey(
        StandardLine, on_delete=models.PROTECT, verbose_name='标准科目',
    )
    mapping_source = models.CharField(
        max_length=16, choices=MAPPING_SOURCE_CHOICES, default='MANUAL',
        verbose_name='映射来源',
    )
    confidence_score = models.PositiveSmallIntegerField(
        default=100, verbose_name='置信度', help_text='0-100',
    )
    last_used_at = models.DateTimeField(auto_now=True, verbose_name='最近使用时间')

    # V2 预留：按比例拆分场景
    split_ratio = models.JSONField(
        default=dict, blank=True, verbose_name='拆分比例',
        help_text='V2 预留：一对多拆分场景，MVP 不使用',
    )

    class Meta:
        verbose_name = '映射记忆'
        verbose_name_plural = '映射记忆'
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'client', 'accounting_standard', 'client_account_code'],
                name='uq_account_mapping',
            ),
        ]
        ordering = ['-last_used_at']

    def __str__(self) -> str:
        return (
            f'{self.client.legal_name} '
            f'[{self.client_account_code}] → {self.standard_line.code}'
        )
