"""
底层 Excel 读取工具。

设计目标:
  - 支持 .xlsx (openpyxl) 和 .xls (xlrd 1.2.0)
  - 封装底层差异，向上统一返回 dict 列表
  - 对单元格类型做归一化（日期、数字、字符串）
  
本模块不涉及业务逻辑，仅提供字节流 → 结构化数据的转换。
"""
from __future__ import annotations

import io
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Any

import openpyxl
from openpyxl.workbook import Workbook

from core.exceptions import ExcelParsingError, UnsupportedFormatError


@dataclass
class RawSheet:
    """从 Excel 解析出的原始 Sheet 数据。"""
    name: str
    header: list[str]
    """表头（第一行）的字符串值。"""
    rows: list[list[Any]] = field(default_factory=list)
    """数据行，每行是与表头等长的值列表。"""
    rows_full: list[list[Any]] = field(default_factory=list)
    """数据行的完整版（不截断到 header 长度），用于扫描尾部 hint 标记等。
    
    一般业务代码应使用 rows；rows_full 仅供 importer 识别示例行使用。
    """


def _detect_format(file_bytes: bytes) -> str:
    """通过 magic bytes 判断 Excel 格式。"""
    if file_bytes[:4] == b'PK\x03\x04':
        return 'xlsx'
    if file_bytes[:8] == b'\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1':
        return 'xls'
    raise UnsupportedFormatError(detail={'detected': 'unknown'})


def read_workbook(file_bytes: bytes) -> list[RawSheet]:
    """读取 Excel 字节流，返回所有 Sheet 的原始数据。
    
    Args:
        file_bytes: 上传的 Excel 文件字节。
    
    Returns:
        所有 Sheet 的 RawSheet 列表。第一行作为表头，其余为数据行。
    
    Raises:
        UnsupportedFormatError: 文件不是合法的 xlsx / xls
        ExcelParsingError: 解析过程中的其他错误
    """
    fmt = _detect_format(file_bytes)
    try:
        if fmt == 'xlsx':
            return _read_xlsx(file_bytes)
        return _read_xls(file_bytes)
    except (UnsupportedFormatError, ExcelParsingError):
        raise
    except Exception as e:
        raise ExcelParsingError(
            detail={'format': fmt, 'error': str(e)}
        ) from e


def _read_xlsx(file_bytes: bytes) -> list[RawSheet]:
    """读取 .xlsx 格式。"""
    wb: Workbook = openpyxl.load_workbook(
        io.BytesIO(file_bytes),
        read_only=True,
        data_only=True,  # 公式单元格返回缓存的计算值
    )
    try:
        result: list[RawSheet] = []
        for ws in wb.worksheets:
            header, rows, rows_full = _extract_sheet_data(ws)
            result.append(RawSheet(
                name=ws.title, header=header,
                rows=rows, rows_full=rows_full,
            ))
        return result
    finally:
        wb.close()


def _extract_sheet_data(ws) -> tuple[list[str], list[list[Any]], list[list[Any]]]:
    """从 openpyxl worksheet 提取表头、数据行（截断）、数据行（完整）。"""
    iterator = ws.iter_rows(values_only=True)

    # 表头：第一行非空字符串单元格
    header: list[str] = []
    try:
        first_row = next(iterator)
        header = [_stringify_header(c) for c in first_row]
    except StopIteration:
        return [], [], []

    # 修剪尾部空列（如果表头最后几列都是空）
    while header and header[-1] == '':
        header.pop()

    col_count = len(header)

    # 数据行
    rows: list[list[Any]] = []
    rows_full: list[list[Any]] = []
    for row in iterator:
        if row is None:
            continue
        # 完整版：保留所有列（用于 hint 检测）
        full_values = list(row)
        # 对齐到表头列数（多余的丢弃，不足的补 None）
        values = list(row[:col_count])
        while len(values) < col_count:
            values.append(None)
        # 全空行跳过（按表头列数内的内容判断）
        if all(v is None or (isinstance(v, str) and v.strip() == '') for v in values):
            # 但要继续看完整行是否全空（含尾部）
            if all(v is None or (isinstance(v, str) and v.strip() == '') for v in full_values):
                continue
        rows.append(values)
        rows_full.append(full_values)

    return header, rows, rows_full


def _stringify_header(cell: Any) -> str:
    """表头单元格规范化为字符串。"""
    if cell is None:
        return ''
    if isinstance(cell, str):
        return cell.strip()
    return str(cell).strip()


def _read_xls(file_bytes: bytes) -> list[RawSheet]:
    """读取老版 .xls 格式（用 xlrd 1.2.0）。"""
    try:
        import xlrd
    except ImportError as e:
        raise ExcelParsingError(
            detail={'reason': 'xlrd 未安装，无法处理 .xls'}
        ) from e

    try:
        book = xlrd.open_workbook(file_contents=file_bytes)
    except Exception as e:
        raise ExcelParsingError(
            detail={'format': 'xls', 'error': str(e)}
        ) from e

    result: list[RawSheet] = []
    for sheet_idx in range(book.nsheets):
        sheet = book.sheet_by_index(sheet_idx)
        if sheet.nrows == 0:
            continue

        # 表头
        header_row = sheet.row_values(0)
        header = [_stringify_header(v) for v in header_row]
        while header and header[-1] == '':
            header.pop()
        col_count = len(header)

        # 数据行
        rows: list[list[Any]] = []
        rows_full: list[list[Any]] = []
        for i in range(1, sheet.nrows):
            full_row_values = list(sheet.row_values(i))
            row_values = list(sheet.row_values(i)[:col_count])
            while len(row_values) < col_count:
                row_values.append(None)
            # 规范化日期值（xlrd 把日期读成 float）
            for j, cell in enumerate(sheet.row(i)[:col_count]):
                if cell.ctype == xlrd.XL_CELL_DATE:
                    try:
                        dt = xlrd.xldate_as_datetime(cell.value, book.datemode)
                        row_values[j] = dt
                    except Exception:
                        pass
            is_empty_head = all(
                v is None or (isinstance(v, str) and v.strip() == '') or v == ''
                for v in row_values
            )
            is_empty_full = all(
                v is None or (isinstance(v, str) and v.strip() == '') or v == ''
                for v in full_row_values
            )
            if is_empty_head and is_empty_full:
                continue
            rows.append(row_values)
            rows_full.append(full_row_values)

        result.append(RawSheet(
            name=sheet.name, header=header,
            rows=rows, rows_full=rows_full,
        ))

    return result


# ============================================================
# 单元格值解析
# ============================================================

def parse_cell(value: Any, col_type: str, decimal_places: int = 2) -> Any:
    """将单元格原始值按列类型解析。
    
    None 和空字符串都归一化为 None（代表该单元格未填）。
    """
    # 空值归一
    if value is None:
        return None
    if isinstance(value, str) and value.strip() == '':
        return None

    if col_type in ('str', 'text'):
        return str(value).strip()

    if col_type == 'int':
        try:
            if isinstance(value, (int, float)):
                return int(value)
            return int(str(value).strip())
        except (ValueError, TypeError) as e:
            raise ValueError(f"无法解析为整数：{value!r}") from e

    if col_type == 'decimal':
        return _parse_decimal(value, decimal_places)

    if col_type == 'date':
        return _parse_date(value)

    if col_type == 'datetime':
        return _parse_datetime(value)

    if col_type == 'bool':
        return _parse_bool(value)

    if col_type == 'enum':
        return str(value).strip()  # 校验在上层按 choices 做

    raise ValueError(f"不支持的列类型：{col_type}")


def _parse_decimal(value: Any, decimal_places: int) -> Decimal:
    try:
        if isinstance(value, Decimal):
            d = value
        elif isinstance(value, (int, float)):
            d = Decimal(str(value))
        else:
            # 去除千分位逗号、百分号等常见字符
            s = str(value).strip().replace(',', '').replace('，', '')
            if s.endswith('%'):
                d = Decimal(s[:-1]) / Decimal(100)
            else:
                d = Decimal(s)
        # 规范化小数位
        quantizer = Decimal('1').scaleb(-decimal_places)
        return d.quantize(quantizer)
    except (InvalidOperation, ValueError) as e:
        raise ValueError(f"无法解析为小数：{value!r}") from e


def _parse_date(value: Any) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        s = value.strip()
        # 常见中文日期格式
        for fmt in ('%Y-%m-%d', '%Y/%m/%d', '%Y.%m.%d', '%Y年%m月%d日'):
            try:
                return datetime.strptime(s, fmt).date()
            except ValueError:
                continue
    raise ValueError(f"无法解析为日期：{value!r}")


def _parse_datetime(value: Any) -> datetime:
    if isinstance(value, datetime):
        return value
    if isinstance(value, date):
        return datetime.combine(value, datetime.min.time())
    if isinstance(value, str):
        s = value.strip()
        for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d', '%Y/%m/%d %H:%M:%S', '%Y/%m/%d'):
            try:
                return datetime.strptime(s, fmt)
            except ValueError:
                continue
    raise ValueError(f"无法解析为日期时间：{value!r}")


def _parse_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return bool(value)
    if isinstance(value, str):
        s = value.strip().lower()
        if s in ('true', 'yes', 'y', '是', '1', 'on'):
            return True
        if s in ('false', 'no', 'n', '否', '0', 'off', ''):
            return False
    raise ValueError(f"无法解析为布尔值：{value!r}")
