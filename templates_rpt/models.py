"""
审计报告模板管理。

报告模板使用 docxtpl (Jinja2 语法) 而不是 openpyxl：
  - Word 文档格式复杂
  - docxtpl 原生支持 {{ variable }} 和 {%tr for %} 等模板语法
  - 对表格循环、条件渲染友好

模型关系:
  ReportTemplate (报告模板库)
    └── GeneratedReport (生成的报告实例)
"""
from django.db import models

from core.models import BaseModel


class ReportTemplate(BaseModel):
    """审计报告模板。"""

    ACCOUNTING_STANDARD_CHOICES = [
        ('CAS', 'CAS 企业会计准则'),
        ('SME', 'SME 小企业会计准则'),
    ]

    name = models.CharField(max_length=128, verbose_name='模板名称')
    accounting_standard = models.CharField(
        max_length=16, choices=ACCOUNTING_STANDARD_CHOICES, default='CAS',
        verbose_name='会计制度',
    )
    template_file = models.FileField(
        upload_to='template_uploads/', verbose_name='模板文件',
    )
    detected_slots = models.JSONField(
        default=list, blank=True, verbose_name='已识别槽位',
    )
    is_active = models.BooleanField(default=True, verbose_name='是否启用')

    class Meta:
        verbose_name = '报告模板'
        verbose_name_plural = '报告模板库'
        ordering = ['name']

    def __str__(self) -> str:
        return self.name


class GeneratedReport(BaseModel):
    """生成的审计报告实例。"""

    engagement = models.ForeignKey(
        'engagements.Engagement', on_delete=models.CASCADE,
        related_name='reports', verbose_name='所属项目',
    )
    template = models.ForeignKey(
        ReportTemplate, on_delete=models.PROTECT,
        verbose_name='使用的模板',
    )
    generated_file = models.FileField(
        upload_to='generated_rpt/', verbose_name='生成的报告',
    )
    filled_slots = models.JSONField(
        default=dict, blank=True, verbose_name='填充时的槽位值快照',
    )

    class Meta:
        verbose_name = '生成的报告'
        verbose_name_plural = '生成的报告'
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.engagement.engagement_no} - {self.template.name}'
