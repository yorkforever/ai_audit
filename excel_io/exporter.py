"""
通用导出器。

从业务数据（list[dict]）+ Schema 生成 Excel 字节流。
导出的 Excel 与导入模板格式一致（可循环导入导出）。
"""
from __future__ import annotations

from typing import Any

from .base import ColumnSchema, SheetSchema
from .writers import (
    create_sheet,
    new_workbook,
    workbook_to_bytes,
    write_row,
)


def export_to_excel(
    data_by_sheet: dict[str, list[dict[str, Any]]],
    schemas: list[SheetSchema],
) -> bytes:
    """把按 Sheet 组织的业务数据导出为 Excel。
    
    Args:
        data_by_sheet: {sheet_name: [row_dict, ...]}
        schemas: Schema 列表（与导入共用同一套）
    
    Returns:
        Excel 字节流
    """
    wb = new_workbook()

    for schema in schemas:
        labels = [col.label for col in schema.columns]
        widths = [col.width for col in schema.columns]
        comments = [_format_minimal_comment(col) for col in schema.columns]

        ws = create_sheet(
            wb,
            sheet_name=schema.sheet_name,
            header_labels=labels,
            column_widths=widths,
            header_comments=comments,
        )

        rows_data = data_by_sheet.get(schema.sheet_name, [])
        for row_idx, row_data in enumerate(rows_data, start=2):
            values = _row_values_in_order(schema, row_data)
            write_row(ws, row_idx, values, is_example=False)

    return workbook_to_bytes(wb)


def _row_values_in_order(schema: SheetSchema, row_data: dict[str, Any]) -> list[Any]:
    """按 schema.columns 顺序从行数据中抽取值。"""
    values: list[Any] = []
    for col in schema.columns:
        v = row_data.get(col.key)
        # enum 类型：将存储的 value 转回中文 display
        if col.type == 'enum' and v is not None:
            for val, display in col.choices:
                if val == v:
                    v = display
                    break
        values.append(v)
    return values


def _format_minimal_comment(col: ColumnSchema) -> str:
    """导出文件的批注比模板更简洁（不提示必填）。"""
    if col.help_text:
        return col.help_text
    return ''
