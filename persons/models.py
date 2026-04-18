"""
全所人员花名册。

MVP 阶段:
  - 助理不做登录，只作为项目组成员名录
  - is_partner / is_eqr 为未来 L3-A / L3-C 角色预留，MVP 不使用
"""
from django.db import models

from core.models import BaseModel


class PersonPool(BaseModel):
    """人员花名册。"""

    employee_id = models.CharField(
        max_length=32, db_index=True, verbose_name='员工编号',
    )
    name = models.CharField(max_length=64, verbose_name='姓名')
    phone = models.CharField(max_length=20, blank=True, default='', verbose_name='手机号')
    email = models.EmailField(blank=True, default='', verbose_name='邮箱')

    is_pm = models.BooleanField(
        default=False, verbose_name='是否项目经理',
        help_text='勾选后可被指派为项目经理',
    )
    is_active = models.BooleanField(default=True, verbose_name='在职状态')

    # V2 预留字段，MVP 不使用
    is_partner = models.BooleanField(default=False, verbose_name='是否合伙人')
    is_eqr = models.BooleanField(default=False, verbose_name='是否质控合伙人 (EQR)')

    class Meta:
        verbose_name = '人员'
        verbose_name_plural = '人员花名册'
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'employee_id'],
                name='uq_person_employee_id',
            ),
        ]
        ordering = ['employee_id']

    def __str__(self) -> str:
        return f'{self.name} ({self.employee_id})'
