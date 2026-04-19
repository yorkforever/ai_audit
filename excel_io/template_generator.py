"""
从 SheetSchema 列表生成空白导入模板。

生成的模板特点:
  - 表头用中文 label
  - 每列 width 按 schema 指定
  - 表头单元格附加 help_text 批注
  - 若 schema.example_row 非空，写入第 2 行作为示例行
  - 示例行带浅橙背景 + 尾列"示例行，不需要删除"提示（按决策 5）
  - 首行冻结，便于滚动查看表头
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


def generate_template_from_schemas(schemas: list[SheetSchema]) -> bytes:
    """根据 Schema 列表生成空白模板 Excel。"""
    wb = new_workbook()

    for schema in schemas:
        labels = [col.label for col in schema.columns]
        widths = [col.width for col in schema.columns]
        comments = [_format_comment(col) for col in schema.columns]

        ws = create_sheet(
            wb,
            sheet_name=schema.sheet_name,
            header_labels=labels,
            column_widths=widths,
            header_comments=comments,
        )

        # 若有 notes，放在最后一列外侧（避免干扰数据列）
        if schema.notes:
            note_col = len(labels) + 2  # 空一列
            note_cell = ws.cell(row=1, column=note_col, value=f'💡 {schema.notes}')
            from openpyxl.styles import Font
            note_cell.font = Font(name='微软雅黑', size=9, italic=True, color='6B7280')

        # 示例行（若提供）
        if schema.example_row:
            example_values = _schema_values_in_order(schema, schema.example_row)
            write_row(
                ws,
                row_idx=2,
                values=example_values,
                is_example=True,
                append_hint=True,
            )

    return workbook_to_bytes(wb)


def _format_comment(col: ColumnSchema) -> str:
    """格式化列批注文字。"""
    parts = []
    if col.required:
        parts.append('【必填】')
    else:
        parts.append('【选填】')

    type_desc = _describe_type(col)
    parts.append(f'类型：{type_desc}')

    if col.help_text:
        parts.append(col.help_text)

    return '\n'.join(parts)


def _describe_type(col: ColumnSchema) -> str:
    """列类型的中文描述。"""
    desc_map = {
        'str': '文本',
        'text': '长文本',
        'int': '整数',
        'decimal': f'小数（{col.decimal_places} 位）',
        'date': '日期（YYYY-MM-DD）',
        'datetime': '日期时间',
        'bool': '是 / 否',
        'enum': '枚举',
    }
    base = desc_map.get(col.type, col.type)
    if col.type == 'enum':
        choices_txt = ' / '.join(f'{v}({d})' for v, d in col.choices)
        base = f'{base}：{choices_txt}'
    if col.max_length:
        base += f'（最长 {col.max_length} 字符）'
    return base


def _schema_values_in_order(schema: SheetSchema, data: dict[str, Any]) -> list[Any]:
    """按 schema.columns 的顺序，从 data dict 取出值列表。"""
    return [data.get(col.key) for col in schema.columns]
