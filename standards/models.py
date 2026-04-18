"""
标准底稿科目 —— 事务所 A1 审定表的统一科目容器。

MVP 阶段只做 CAS 91 项。
name_en / SME / IFRS / HK_GAAP 等为未来扩展预留，不启用。
"""
from django.db import models


class StandardLine(models.Model):
    """标准底稿科目（报表项目）。"""

    ACCOUNTING_STANDARD_CHOICES = [
        ('CAS', 'CAS 企业会计准则'),
        ('SME', 'SME 小企业会计准则'),   # MVP 保留枚举，但不灌 49 项数据
        # V2 预留: ('IFRS', 'IFRS'), ('HK_GAAP', 'HK GAAP'),
    ]
    CATEGORY_CHOICES = [
        ('ASSET', '资产'),
        ('LIABILITY', '负债'),
        ('EQUITY', '所有者权益'),
        ('INCOME', '损益'),
        ('OCI', '其他综合收益'),
    ]

    accounting_standard = models.CharField(
        max_length=16, choices=ACCOUNTING_STANDARD_CHOICES, db_index=True,
        verbose_name='会计制度',
    )
    code = models.CharField(max_length=32, db_index=True, verbose_name='科目编码')
    name = models.CharField(max_length=128, verbose_name='科目名称')
    name_en = models.CharField(
        max_length=128, blank=True, default='',
        verbose_name='英文名称', help_text='V3 i18n 预留，MVP 不填',
    )
    category = models.CharField(
        max_length=32, choices=CATEGORY_CHOICES, verbose_name='科目大类',
    )
    display_order = models.PositiveIntegerField(default=0, verbose_name='显示顺序')
    is_active = models.BooleanField(default=True, verbose_name='是否启用')

    class Meta:
        verbose_name = '标准底稿科目'
        verbose_name_plural = '标准底稿科目'
        unique_together = [('accounting_standard', 'code')]
        ordering = ['accounting_standard', 'display_order']

    def __str__(self) -> str:
        return f'[{self.code}] {self.name}'
