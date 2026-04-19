"""
通用导入解析器。

职责:
  1. 把上传的 Excel 字节流按 SheetSchema 列表解析为 (sheet_name, row_data, issues) 元组
  2. 不涉及数据库写入，纯内存解析
  3. 把所有类型错误、必填缺失、枚举非法等问题聚合到 issues 列表
  4. 自动识别并跳过"示例行"

业务层（如 ClientIO）拿到解析结果后，自行决定：
  - 哪些行是新建
  - 哪些行是冲突（已存在）
  - 哪些行是更新
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .base import (
    ColumnSchema,
    IssueLevel,
    PreviewIssue,
    SheetSchema,
)
from .readers import RawSheet, parse_cell, read_workbook
from .writers import EXAMPLE_HINT_TEXT


@dataclass
class ParsedSheet:
    """按 Schema 解析后的 Sheet 数据。"""
    sheet_name: str
    rows: list[dict[str, Any]] = field(default_factory=list)
    """每行是 {column_key: value} 字典。不合法的单元格值填 None。"""
    row_indexes: list[int] = field(default_factory=list)
    """每行对应的 Excel 行号（1-indexed；表头是第 1 行，数据从第 2 行起）。"""
    issues: list[PreviewIssue] = field(default_factory=list)


def parse_excel_by_schemas(
    file_bytes: bytes,
    schemas: list[SheetSchema],
) -> list[ParsedSheet]:
    """按 Schema 列表解析 Excel。
    
    返回与 schemas 顺序一致的 ParsedSheet 列表。
    缺失的 Sheet 不报错，返回空 ParsedSheet（但记录 WARNING）。
    """
    raw_sheets = read_workbook(file_bytes)
    raw_by_name: dict[str, RawSheet] = {s.name: s for s in raw_sheets}

    parsed_list: list[ParsedSheet] = []
    for schema in schemas:
        parsed = _parse_one_sheet(schema, raw_by_name.get(schema.sheet_name))
        parsed_list.append(parsed)

    return parsed_list


def _parse_one_sheet(
    schema: SheetSchema,
    raw: RawSheet | None,
) -> ParsedSheet:
    """解析单个 Sheet。"""
    parsed = ParsedSheet(sheet_name=schema.sheet_name)

    if raw is None:
        parsed.issues.append(PreviewIssue(
            sheet_name=schema.sheet_name,
            row_index=0,
            level=IssueLevel.WARNING,
            message=f'Excel 中缺少 Sheet: {schema.sheet_name}',
        ))
        return parsed

    # 建立 Excel 表头 → Schema 列 的映射
    # 允许表头顺序不一致；缺列记 WARNING；多列忽略
    # 用 list of tuples 而不是 dict，因为 ColumnSchema 含 list 字段不 hashable
    header_to_col_idx: dict[str, int] = {
        label: idx for idx, label in enumerate(raw.header)
    }
    col_to_excel_idx: list[tuple[ColumnSchema, int | None]] = []
    for col in schema.columns:
        idx = header_to_col_idx.get(col.label)
        col_to_excel_idx.append((col, idx))
        if idx is None:
            level = IssueLevel.ERROR if col.required else IssueLevel.WARNING
            parsed.issues.append(PreviewIssue(
                sheet_name=schema.sheet_name,
                row_index=1,
                level=level,
                column_key=col.key,
                message=f"Excel 中缺少列：{col.label}" + (
                    "（该列必填）" if col.required else ""
                ),
            ))

    # 逐行解析（Excel 行号从 2 起）
    # 同时遍历 rows（截断到表头列数）和 rows_full（完整行，用于检测示例行标记）
    for data_row_idx, (row_values, row_values_full) in enumerate(
        zip(raw.rows, raw.rows_full), start=2
    ):
        if _is_example_row(row_values_full):
            continue  # 示例行跳过

        row_data, row_issues = _parse_one_row(
            schema, row_values, col_to_excel_idx, data_row_idx
        )
        if row_data is not None:
            parsed.rows.append(row_data)
            parsed.row_indexes.append(data_row_idx)
        parsed.issues.extend(row_issues)

    return parsed


def _is_example_row(row_values: list[Any]) -> bool:
    """判断一行是否为"示例行"。
    
    识别依据：行内任一单元格（含表头列之外的尾部提示列）包含
    '示例行，不需要删除' 文字。
    """
    for v in row_values:
        if isinstance(v, str) and EXAMPLE_HINT_TEXT in v:
            return True
    return False


def _parse_one_row(
    schema: SheetSchema,
    row_values: list[Any],
    col_to_excel_idx: list[tuple[ColumnSchema, int | None]],
    excel_row_idx: int,
) -> tuple[dict[str, Any] | None, list[PreviewIssue]]:
    """解析一行数据。
    
    Returns:
        (row_data, issues) —— row_data 为 None 表示该行因严重错误被丢弃
    """
    row_data: dict[str, Any] = {}
    issues: list[PreviewIssue] = []
    has_error = False

    for col, excel_idx in col_to_excel_idx:
        if excel_idx is None:
            # 列在 Excel 中缺失，填 None；必填的错误已在 sheet 级记过
            row_data[col.key] = None
            continue

        raw_value = row_values[excel_idx] if excel_idx < len(row_values) else None

        try:
            parsed_value = parse_cell(
                raw_value,
                col.type,
                decimal_places=col.decimal_places,
            )
        except ValueError as e:
            issues.append(PreviewIssue(
                sheet_name=schema.sheet_name,
                row_index=excel_row_idx,
                level=IssueLevel.ERROR,
                column_key=col.key,
                message=f'{col.label}：{e}',
                current_value=raw_value,
            ))
            has_error = True
            continue

        # 必填校验
        if col.required and parsed_value is None:
            issues.append(PreviewIssue(
                sheet_name=schema.sheet_name,
                row_index=excel_row_idx,
                level=IssueLevel.ERROR,
                column_key=col.key,
                message=f'{col.label}：必填',
            ))
            has_error = True
            continue

        # 枚举校验
        if col.type == 'enum' and parsed_value is not None:
            valid_values = {v for v, _ in col.choices}
            valid_displays = {d: v for v, d in col.choices}
            if parsed_value in valid_displays:
                # 用户填的是中文显示名，转回 value
                parsed_value = valid_displays[parsed_value]
            elif parsed_value not in valid_values:
                issues.append(PreviewIssue(
                    sheet_name=schema.sheet_name,
                    row_index=excel_row_idx,
                    level=IssueLevel.ERROR,
                    column_key=col.key,
                    message=f'{col.label}：不在允许的枚举值中（{parsed_value}）',
                    current_value=raw_value,
                ))
                has_error = True
                continue

        # 字符串长度校验
        if col.max_length and isinstance(parsed_value, str):
            if len(parsed_value) > col.max_length:
                issues.append(PreviewIssue(
                    sheet_name=schema.sheet_name,
                    row_index=excel_row_idx,
                    level=IssueLevel.ERROR,
                    column_key=col.key,
                    message=f'{col.label}：超过最大长度 {col.max_length}',
                    current_value=raw_value,
                ))
                has_error = True
                continue

        row_data[col.key] = parsed_value

    if has_error:
        return None, issues
    return row_data, issues
