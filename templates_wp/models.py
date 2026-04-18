"""
底稿模板管理。

模型关系:
  WorkingPaperTemplate (模板库，全局共享)
    └── GeneratedWorkingPaper (生成的底稿实例，按项目×模板一份)

MVP 阶段设计:
  - 模板需要人工预标注槽位（在 Excel 里写 {{std:A01.amount:closing}} 等占位符）
  - 上传后系统扫描识别所有槽位
  - 生成时按槽位从项目数据中取值替换
  - 原模板的合并单元格、字体、颜色、公式全部保留（openpyxl 加载后直接修改槽位）

后续阶段（阶段 5）会实现完整的填充引擎。
"""
from django.db import models

from core.models import BaseModel


class WorkingPaperTemplate(BaseModel):
    """底稿模板（全局共享，所有项目复用）。"""

    PHASE_CHOICES = [
        ('PLANNING', '计划阶段'),
        ('EXECUTION', '执行阶段'),
        ('COMPLETION', '完成阶段'),
    ]
    ACCOUNTING_STANDARD_CHOICES = [
        ('CAS', 'CAS 企业会计准则'),
        ('SME', 'SME 小企业会计准则'),
    ]

    index_code = models.CharField(
        max_length=32, db_index=True, verbose_name='索引号',
        help_text="审计底稿标准索引号，如 A1 / B1 / D / U",
    )
    name = models.CharField(max_length=128, verbose_name='底稿名称')
    phase = models.CharField(
        max_length=16, choices=PHASE_CHOICES, default='EXECUTION',
        verbose_name='所属阶段',
    )
    accounting_standard = models.CharField(
        max_length=16, choices=ACCOUNTING_STANDARD_CHOICES, default='CAS',
        verbose_name='会计制度',
    )
    standard_line = models.ForeignKey(
        'standards.StandardLine', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='wp_templates',
        verbose_name='关联标准科目',
        help_text='该底稿主要关联的标准项目（如 A1 对应货币资金）',
    )
    template_file = models.FileField(
        upload_to='template_uploads/', verbose_name='模板文件',
    )
    detected_slots = models.JSONField(
        default=list, blank=True, verbose_name='已识别槽位',
        help_text="模板解析后的槽位列表，阶段 5 实现",
    )
    is_active = models.BooleanField(default=True, verbose_name='是否启用')

    class Meta:
        verbose_name = '底稿模板'
        verbose_name_plural = '底稿模板库'
        unique_together = [('tenant_id', 'index_code', 'accounting_standard')]
        ordering = ['index_code']

    def __str__(self) -> str:
        return f'[{self.index_code}] {self.name}'


class GeneratedWorkingPaper(BaseModel):
    """生成的底稿实例。"""

    STATUS_CHOICES = [
        ('GENERATED', '已生成，待分发'),
        ('DISTRIBUTED', '已分发 (PM 线下标记)'),
        ('RETURNED', '已回传'),
        ('ACCEPTED', '已接收'),
    ]

    engagement = models.ForeignKey(
        'engagements.Engagement', on_delete=models.CASCADE,
        related_name='working_papers', verbose_name='所属项目',
    )
    template = models.ForeignKey(
        WorkingPaperTemplate, on_delete=models.PROTECT,
        verbose_name='使用的模板',
    )
    generated_file = models.FileField(
        upload_to='generated_wp/', verbose_name='生成的文件',
    )
    filled_slots = models.JSONField(
        default=dict, blank=True, verbose_name='填充时的槽位值快照',
    )
    status = models.CharField(
        max_length=16, choices=STATUS_CHOICES, default='GENERATED',
        verbose_name='状态',
    )

    # 回传相关
    returned_file = models.FileField(
        upload_to='wp_uploads_returned/', null=True, blank=True,
        verbose_name='回传文件',
    )
    returned_at = models.DateTimeField(null=True, blank=True, verbose_name='回传时间')
    returned_by_name = models.CharField(
        max_length=64, blank=True, default='',
        verbose_name='回传助理姓名',
        help_text='自由填写，MVP 阶段不关联 PersonPool',
    )

    class Meta:
        verbose_name = '生成的底稿'
        verbose_name_plural = '生成的底稿'
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.engagement.engagement_no} - {self.template.index_code}'
