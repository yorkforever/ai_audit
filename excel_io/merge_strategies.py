"""
合并策略的语义实现。

对每一行数据，根据 (新值, 现有值, 策略) 决定最终写入值。

策略语义:
  MERGE     —— 空字段填空，非空字段保留（即"只补空白"）
  OVERWRITE —— 完全替换（新值 None 也视为清空现有值）

"空值"的定义:
  - None
  - 空字符串 ''
  - 未出现在 dict 中（等同 None）
"""
from __future__ import annotations

from typing import Any

from .base import MergeStrategy


def merge_row(
    new_data: dict[str, Any],
    existing_data: dict[str, Any] | None,
    strategy: MergeStrategy,
) -> dict[str, Any]:
    """按策略合并一行数据。
    
    Args:
        new_data: 本次导入的数据
        existing_data: 数据库中现有数据（None 表示新建）
        strategy: 合并策略
    
    Returns:
        最终要写入的字段字典
    """
    if existing_data is None:
        # 新建：去掉显式的 None，让数据库用默认值
        return {k: v for k, v in new_data.items() if not _is_empty(v)}

    if strategy == MergeStrategy.OVERWRITE:
        # 覆盖：以新值为准，但 None 值保留现有
        # 注：按用户决策，OVERWRITE 语义是"完全替换"，也包括清空
        result = dict(existing_data)
        result.update(new_data)
        return result

    # MERGE：只填空字段
    result = dict(existing_data)
    for key, new_val in new_data.items():
        if _is_empty(new_val):
            continue
        existing_val = existing_data.get(key)
        if _is_empty(existing_val):
            result[key] = new_val
    return result


def _is_empty(value: Any) -> bool:
    """判断值是否为"空"。"""
    if value is None:
        return True
    if isinstance(value, str) and value.strip() == '':
        return True
    return False
