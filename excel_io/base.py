"""
Excel IO 的核心抽象类型。

数据结构体系:

  ColumnSchema  定义 Sheet 的一个列
    ↓
  SheetSchema   定义一个 Sheet（含多列）
    ↓
  ExcelIOBase   定义一个业务对象的完整 IO（含多 Sheet）

流程:

  用户上传 Excel
    ↓
  ExcelIOBase.preview_import(bytes) → PreviewResult
    ↓ (含 token，数据暂存 session)
  前端展示预览
    ↓
  ExcelIOBase.commit_import(token, strategy) → ImportResult
    ↓ 实际写入
    
导出:
  ExcelIOBase.export_to_excel() → bytes
  ExcelIOBase.generate_template() → bytes (空白模板含示例行)
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


# ============================================================
# 列 / Sheet 级 Schema 定义
# ============================================================

@dataclass
class ColumnSchema:
    """单列定义。
    
    在 Excel 中:
      - label 是显示在表头的中文列名
      - help_text 是批注（鼠标悬停显示）
    
    在业务侧:
      - key 是解析后返回的字段 key
      - type 决定如何解析单元格值
    """
    key: str
    label: str
    required: bool = False
    type: str = 'str'
    """支持的 type 值:
       str / text / int / decimal / date / datetime / bool / enum
    """
    choices: list[tuple[str, str]] = field(default_factory=list)
    """enum 类型的选项列表: [(value, display_name), ...]
    
    导入时接受 value 或 display_name 均可（用户习惯不同）。
    """
    width: int = 20
    """Excel 列宽（字符单位）。"""
    help_text: str = ''
    """列批注，将附加到该列的表头单元格。"""
    max_length: int | None = None
    """字符串类型的最大长度限制。"""
    decimal_places: int = 2
    """decimal 类型的小数位数（默认 2 位，对齐金额规约）。"""

    def __post_init__(self) -> None:
        if self.type == 'enum' and not self.choices:
            raise ValueError(f"枚举列 '{self.key}' 必须提供 choices")


@dataclass
class SheetSchema:
    """单 Sheet 定义。
    
    row_mode 决定数据布局:
      'single'   - 横表，一个 Sheet 只有一行数据（如卡片六的重要性水平配置）
      'multiple' - 明细表，N 行数据（如客户档案、关联方清单）
    """
    sheet_name: str
    columns: list[ColumnSchema]
    row_mode: str = 'multiple'
    example_row: dict[str, Any] = field(default_factory=dict)
    """示例行的数据，会在生成模板时写入第一行数据位置。
    
    按决策 A/B 的约定:
      - 示例行会出现在模板中
      - 在示例行的尾列追加文字'示例行，不需要删除'
      - 导入时自动跳过匹配示例行特征的行
    """
    notes: str = ''
    """Sheet 的说明文字，会写入第 1 行上方的备注区。"""

    def get_column(self, key: str) -> ColumnSchema | None:
        for col in self.columns:
            if col.key == key:
                return col
        return None

    def get_column_by_label(self, label: str) -> ColumnSchema | None:
        for col in self.columns:
            if col.label == label:
                return col
        return None


# ============================================================
# 合并策略
# ============================================================

class MergeStrategy(str, Enum):
    """合并策略。"""
    MERGE = 'MERGE'
    """合并：导入的非空字段填入现有记录的空字段；现有非空字段不覆盖。"""

    OVERWRITE = 'OVERWRITE'
    """覆盖：导入的字段完全替换现有字段。"""


# ============================================================
# 预览 / 导入结果
# ============================================================

class IssueLevel(str, Enum):
    """问题严重级别。"""
    WARNING = 'WARNING'  # 非阻断，会被接受但需要用户留意
    CONFLICT = 'CONFLICT'  # 冲突（记录已存在），按合并策略处理
    ERROR = 'ERROR'  # 错误，该行会被跳过


@dataclass
class PreviewIssue:
    """预览阶段识别到的问题（单行单条）。"""
    sheet_name: str
    row_index: int  # Excel 行号（从 1 开始，含表头；数据行从 2 开始）
    level: IssueLevel
    column_key: str = ''  # 空表示行级问题
    message: str = ''
    # 问题上下文（给前端显示）
    current_value: Any = None
    existing_value: Any = None  # 冲突场景下的现有值


@dataclass
class PreviewResult:
    """预览结果。
    
    preview_token 会被后端缓存到 session，前端保留后传回 commit_import。
    """
    preview_token: str
    total_rows: int
    will_create_count: int  # 将新增
    will_update_count: int  # 将更新
    conflict_count: int  # 冲突（按合并策略处理后的实际动作由 commit 时决定）
    error_count: int  # 错误（将跳过）
    issues: list[PreviewIssue] = field(default_factory=list)
    parsed_rows: list[dict[str, Any]] = field(default_factory=list)
    """按 (sheet_name, row_data) 组织的解析数据，前端可展示摘要。
    MVP 阶段不把所有行数据送回前端（量大），只在后端 session 里存。
    """


@dataclass
class ImportResult:
    """实际导入结果。"""
    total_rows: int
    created_count: int
    updated_count: int
    skipped_count: int
    failed_count: int
    issues: list[PreviewIssue] = field(default_factory=list)
    """本次导入过程中的问题（含预览阶段标记的 + commit 时新发现的）。"""

    @property
    def is_success(self) -> bool:
        """是否完全成功（无错误、无跳过）。"""
        return self.failed_count == 0 and self.skipped_count == 0


# ============================================================
# Excel IO 基类
# ============================================================

class ExcelIOBase(ABC):
    """Excel 导入导出的抽象基类。
    
    每个需要 Excel 导入导出的业务对象，继承本类并实现几个关键方法。
    
    使用示例（未来 clients 模块）:
        class ClientIO(ExcelIOBase):
            @property
            def schemas(self):
                return [SheetSchema(
                    sheet_name='客户档案',
                    columns=[...]
                )]
            
            def _process_row(self, sheet_name, row_data, existing):
                # 业务逻辑：决定新建/更新/冲突
                ...
        
        io = ClientIO()
        preview = io.preview_import(uploaded_bytes)
        # 展示 preview 给用户确认
        result = io.commit_import(preview.preview_token, MergeStrategy.MERGE)
    """

    # ----- 子类必须实现 -----

    @property
    @abstractmethod
    def schemas(self) -> list[SheetSchema]:
        """返回本业务对象的 Sheet 列表。"""

    @abstractmethod
    def preview_import(self, file_bytes: bytes) -> PreviewResult:
        """解析 Excel 并生成预览，不写入数据库。
        
        实现要点:
          1. 用 readers.read_workbook() 读入文件
          2. 对每个 Sheet 按 schema 解析
          3. 对每行调用 _check_row()（子类实现，判断新建/更新/冲突）
          4. 返回 PreviewResult，并把 parsed_rows 存入 session
        """

    @abstractmethod
    def commit_import(
        self,
        preview_token: str,
        strategy: MergeStrategy = MergeStrategy.MERGE,
    ) -> ImportResult:
        """根据预览结果实际写入数据库。
        
        实现要点:
          1. 从 session 取回 parsed_rows
          2. 按 strategy 合并
          3. bulk_create / update 写入
          4. 返回 ImportResult
        """

    # ----- 基类提供的默认实现（子类可覆盖） -----

    @abstractmethod
    def export_to_excel(self) -> bytes:
        """导出当前数据为 Excel。子类实现：从数据库查询数据后调用 writers。"""

    def generate_template(self) -> bytes:
        """生成空白模板（含表头、示例行、列批注）。
        
        默认实现：基于 schemas 自动生成；子类一般不需要覆盖。
        """
        from .template_generator import generate_template_from_schemas
        return generate_template_from_schemas(self.schemas)
