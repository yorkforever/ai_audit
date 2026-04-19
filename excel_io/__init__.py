"""
Excel 导入导出框架。

这是 AI Audit MVP 的通用 Excel IO 基础设施，供：
  - clients 模块：客户档案批量导入/导出
  - persons 模块：人员花名册批量导入/导出
  - engagements 模块：6 张风险评估卡片的批量导入/导出
  - mapping 模块：映射记忆的批量导入/导出
  - 其他未来需要 Excel 双向流转的模块

设计哲学:
  - Schema 独立定义（不依赖 Django Model 的 verbose_name）
  - 两步流：preview_import → commit_import
  - 合并策略：MERGE（空值填补） / OVERWRITE（全量替换）
  - 示例行可选，配"示例行，不需要删除"中文提示
"""
from .base import (
    ColumnSchema,
    SheetSchema,
    PreviewResult,
    ImportResult,
    PreviewIssue,
    IssueLevel,
    ExcelIOBase,
    MergeStrategy,
)

__all__ = [
    'ColumnSchema',
    'SheetSchema',
    'PreviewResult',
    'ImportResult',
    'PreviewIssue',
    'IssueLevel',
    'ExcelIOBase',
    'MergeStrategy',
]
