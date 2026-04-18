"""
客户主表。

MVP 阶段核心字段:
  - identifier_type + identifier: 客户唯一标识
  - legal_name: 客户法定全称

legacy_identifier 等字段为未来升级保留。
"""
from django.db import models

from core.models import BaseModel


class Client(BaseModel):
    """客户档案。"""

    IDENTIFIER_TYPE_CHOICES = [
        ('USCC', '统一社会信用代码'),
        ('ORG_CODE', '组织机构代码'),
        ('OVERSEAS', '境外企业编号'),
        ('OTHER', '其他'),
    ]

    identifier_type = models.CharField(
        max_length=16, choices=IDENTIFIER_TYPE_CHOICES, default='USCC',
        verbose_name='标识类型',
    )
    identifier = models.CharField(
        max_length=64, db_index=True, verbose_name='标识编号',
    )
    legal_name = models.CharField(
        max_length=255, db_index=True, verbose_name='法定全称',
    )
    legacy_identifier = models.CharField(
        max_length=64, blank=True, default='',
        verbose_name='旧组织机构代码',
        help_text='三证合一前的旧代码，未来支持搜索穿透，MVP 阶段保留不用',
    )

    class Meta:
        verbose_name = '客户'
        verbose_name_plural = '客户档案'
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'identifier_type', 'identifier'],
                name='uq_client_identifier',
            ),
        ]
        indexes = [
            models.Index(fields=['tenant_id', 'legal_name']),
        ]

    def __str__(self) -> str:
        return f'{self.legal_name} ({self.identifier})'
