"""
明细账凭证流水。

模型关系:
  VoucherUploadBatch (上传批次, 一个项目可以有多个, 支持按科目拆分上传)
    └── VoucherLine (凭证明细行)

与 TB 的区别:
  - TB 是科目级余额
  - VoucherLine 是凭证级流水
  - 底稿填充时需要聚合 VoucherLine 得到账龄、前五大等
"""
from django.db import models

from core.models import BaseModel
from engagements.models import Engagement


class VoucherUploadBatch(BaseModel):
    """明细账上传批次。
    
    一个项目可以有多个批次（按科目拆分上传场景）。
    """

    engagement = models.ForeignKey(
        Engagement, on_delete=models.CASCADE, related_name='voucher_batches',
        verbose_name='所属项目',
    )
    original_filename = models.CharField(max_length=255, verbose_name='原始文件名')
    file_path = models.CharField(max_length=512, verbose_name='文件路径')
    scope_description = models.CharField(
        max_length=255, blank=True, default='',
        verbose_name='范围描述',
        help_text="本批涵盖的科目，如 '1001 现金、1002 银行存款'",
    )
    row_count = models.PositiveIntegerField(default=0, verbose_name='行数')

    class Meta:
        verbose_name = '明细账批次'
        verbose_name_plural = '明细账批次'
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.engagement.engagement_no} - {self.original_filename}'


class VoucherLine(BaseModel):
    """凭证明细行（最细粒度）。
    
    用于底稿填充的数据源：
      - 按科目汇总得余额
      - 按 counterparty 汇总得前五大往来
      - 按日期范围切片得账龄分析
    """

    engagement = models.ForeignKey(
        Engagement, on_delete=models.CASCADE, related_name='voucher_lines',
        verbose_name='所属项目',
    )
    upload_batch = models.ForeignKey(
        VoucherUploadBatch, on_delete=models.CASCADE, related_name='lines',
        verbose_name='所属批次',
    )

    voucher_date = models.DateField(verbose_name='凭证日期')
    voucher_no = models.CharField(max_length=64, verbose_name='凭证号')
    summary = models.TextField(blank=True, default='', verbose_name='摘要')

    account_code = models.CharField(
        max_length=64, db_index=True, verbose_name='科目编码',
    )
    account_path = models.CharField(
        max_length=512, verbose_name='科目全路径',
        help_text="含辅助核算，如 '1221.01.客户A'",
    )

    debit_amount = models.DecimalField(
        max_digits=18, decimal_places=2, default=0, verbose_name='借方金额',
    )
    credit_amount = models.DecimalField(
        max_digits=18, decimal_places=2, default=0, verbose_name='贷方金额',
    )
    balance = models.DecimalField(
        max_digits=18, decimal_places=2, default=0, verbose_name='余额',
    )

    counterparty = models.CharField(
        max_length=255, blank=True, default='', db_index=True,
        verbose_name='对方单位',
    )

    # 外币（V2 预留）
    original_currency = models.CharField(
        max_length=3, blank=True, default='', verbose_name='原币种',
    )
    original_amount = models.DecimalField(
        max_digits=18, decimal_places=2, null=True, blank=True,
        verbose_name='原币金额',
    )

    class Meta:
        verbose_name = '凭证明细'
        verbose_name_plural = '凭证明细'
        indexes = [
            models.Index(fields=['engagement', 'account_code']),
            models.Index(fields=['engagement', 'voucher_date']),
            models.Index(fields=['engagement', 'counterparty']),
        ]
        ordering = ['voucher_date', 'voucher_no']

    def __str__(self) -> str:
        return f'{self.voucher_date} {self.voucher_no} - {self.account_code}'
