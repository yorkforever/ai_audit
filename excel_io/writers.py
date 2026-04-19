"""
底层 Excel 写入工具。

设计目标:
  - 生成的 Excel 带样式（表头加粗、边框、列宽）
  - 单元格类型写入正确（日期、数字、字符串）
  - 批注附加到表头单元格（悬停显示列说明）

本模块用 openpyxl 实现，只输出 .xlsx 格式。
"""
from __future__ import annotations

import io
from datetime import date, datetime
from decimal import Decimal
from typing import Any

import openpyxl
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook import Workbook
from openpyxl.worksheet.worksheet import Worksheet


# ============================================================
# 样式常量
# ============================================================

HEADER_FONT = Font(name='微软雅黑', size=11, bold=True, color='FFFFFF')
HEADER_FILL = PatternFill('solid', fgColor='4F46E5')  # Indigo-600
HEADER_ALIGN = Alignment(horizontal='center', vertical='center', wrap_text=True)

BODY_FONT = Font(name='微软雅黑', size=10)
BODY_ALIGN = Alignment(horizontal='left', vertical='center', wrap_text=False)

EXAMPLE_FILL = PatternFill('solid', fgColor='FEF3C7')  # Amber-100
EXAMPLE_FONT = Font(name='微软雅黑', size=10, italic=True, color='92400E')  # Amber-800

HINT_FONT = Font(name='微软雅黑', size=9, italic=True, color='6B7280')  # Gray-500

BORDER_THIN = Border(
    left=Side(border_style='thin', color='D1D5DB'),
    right=Side(border_style='thin', color='D1D5DB'),
    top=Side(border_style='thin', color='D1D5DB'),
    bottom=Side(border_style='thin', color='D1D5DB'),
)

# 示例行尾列的提示文字（按决策 A 约定）
EXAMPLE_HINT_TEXT = '示例行，不需要删除'


# ============================================================
# 主要 API
# ============================================================

def new_workbook() -> Workbook:
    """创建一个新工作簿，删除默认 Sheet。"""
    wb = openpyxl.Workbook()
    # openpyxl 新建工作簿默认有一个 Sheet，删除它
    default = wb.active
    if default is not None:
        wb.remove(default)
    return wb


def create_sheet(
    wb: Workbook,
    sheet_name: str,
    header_labels: list[str],
    column_widths: list[int] | None = None,
    header_comments: list[str] | None = None,
) -> Worksheet:
    """在工作簿中创建一个 Sheet 并写入表头。
    
    Args:
        wb: 工作簿对象
        sheet_name: Sheet 名称
        header_labels: 表头列名（中文标签）
        column_widths: 各列宽度（字符单位），省略则默认 20
        header_comments: 各列的批注文字，None 则不加批注
    
    Returns:
        新建的 Worksheet
    """
    ws = wb.create_sheet(title=sheet_name)

    # 写表头
    for col_idx, label in enumerate(header_labels, start=1):
        cell = ws.cell(row=1, column=col_idx, value=label)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = HEADER_ALIGN
        cell.border = BORDER_THIN

        # 批注
        if header_comments and col_idx <= len(header_comments):
            comment_text = header_comments[col_idx - 1]
            if comment_text:
                cell.comment = Comment(comment_text, 'AI Audit')

    # 列宽
    widths = column_widths or [20] * len(header_labels)
    for col_idx, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    # 表头行高
    ws.row_dimensions[1].height = 28

    # 冻结首行
    ws.freeze_panes = 'A2'

    return ws


def write_row(
    ws: Worksheet,
    row_idx: int,
    values: list[Any],
    is_example: bool = False,
    append_hint: bool = False,
) -> None:
    """向 Sheet 写入一行数据。
    
    Args:
        ws: 目标 Sheet
        row_idx: Excel 行号（从 1 开始；数据行一般从 2 起）
        values: 各列的值（按列顺序）
        is_example: 是否示例行，示例行用特殊样式
        append_hint: 是否在最后一个非空单元格的尾列追加"示例行，不需要删除"提示
    """
    for col_idx, value in enumerate(values, start=1):
        cell = ws.cell(row=row_idx, column=col_idx)
        _set_cell_value(cell, value)
        cell.border = BORDER_THIN
        if is_example:
            cell.fill = EXAMPLE_FILL
            cell.font = EXAMPLE_FONT
        else:
            cell.font = BODY_FONT
        cell.alignment = BODY_ALIGN

    if is_example and append_hint:
        # 在示例行的最后一列之后的下一列写提示文字
        hint_col = len(values) + 1
        cell = ws.cell(row=row_idx, column=hint_col, value=EXAMPLE_HINT_TEXT)
        cell.font = HINT_FONT
        cell.alignment = BODY_ALIGN


def _set_cell_value(cell, value: Any) -> None:
    """根据值类型设置单元格值与格式。"""
    if value is None:
        cell.value = None
        return

    if isinstance(value, bool):
        # 注意：bool 是 int 的子类，要先于 int 判断
        cell.value = '是' if value else '否'
        return

    if isinstance(value, (int,)):
        cell.value = value
        cell.number_format = '#,##0'
        return

    if isinstance(value, Decimal):
        cell.value = float(value)
        cell.number_format = '#,##0.00'
        return

    if isinstance(value, float):
        cell.value = value
        cell.number_format = '#,##0.00'
        return

    if isinstance(value, datetime):
        cell.value = value
        cell.number_format = 'yyyy-mm-dd hh:mm:ss'
        return

    if isinstance(value, date):
        cell.value = value
        cell.number_format = 'yyyy-mm-dd'
        return

    cell.value = str(value)


def workbook_to_bytes(wb: Workbook) -> bytes:
    """把工作簿序列化为字节流。"""
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()
