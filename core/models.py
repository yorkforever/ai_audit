"""
核心共用模型基类。

所有业务模型继承 BaseModel 以获得统一的审计字段。
"""
from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class BaseModel(models.Model):
    """所有业务模型的抽象基类。
    
    提供统一的多租户预留字段、乐观锁版本号、审计字段。
    MVP 阶段 tenant_id 恒为 1，version 不做乐观锁校验。
    """
    tenant_id = models.BigIntegerField(
        default=1, db_index=True,
        help_text='多租户预留，MVP 阶段恒为 1',
    )
    version = models.PositiveIntegerField(
        default=0,
        help_text='乐观锁版本号，MVP 阶段不校验',
    )
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        User, on_delete=models.PROTECT,
        related_name='+', null=True, editable=False,
    )
    updated_by = models.ForeignKey(
        User, on_delete=models.PROTECT,
        related_name='+', null=True, editable=False,
    )

    class Meta:
        abstract = True
