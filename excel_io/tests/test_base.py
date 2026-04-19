"""
Excel IO 框架的冒烟测试。

这些测试验证框架在没有具体业务子类的情况下，基础设施是否工作。
运行:
  python manage.py test excel_io.tests
"""
from datetime import date
from decimal import Decimal

from django.test import TestCase

from excel_io.base import (
    ColumnSchema,
    IssueLevel,
    MergeStrategy,
    SheetSchema,
)
from excel_io.exporter import export_to_excel
from excel_io.importer import parse_excel_by_schemas
from excel_io.merge_strategies import merge_row
from excel_io.readers import parse_cell, read_workbook
from excel_io.template_generator import generate_template_from_schemas


# ============================================================
# Schema 定义测试
# ============================================================

class SchemaDefinitionTest(TestCase):
    """测试 Schema 定义的约束。"""

    def test_enum_without_choices_raises(self):
        with self.assertRaises(ValueError):
            ColumnSchema(key='x', label='X', type='enum', choices=[])

    def test_get_column_by_key(self):
        schema = SheetSchema(
            sheet_name='test',
            columns=[
                ColumnSchema(key='a', label='列A'),
                ColumnSchema(key='b', label='列B'),
            ],
        )
        self.assertEqual(schema.get_column('a').label, '列A')
        self.assertIsNone(schema.get_column('not_exist'))

    def test_get_column_by_label(self):
        schema = SheetSchema(
            sheet_name='test',
            columns=[ColumnSchema(key='a', label='列A')],
        )
        self.assertEqual(schema.get_column_by_label('列A').key, 'a')


# ============================================================
# 单元格解析测试
# ============================================================

class CellParsingTest(TestCase):
    """测试 parse_cell 对各种类型的解析。"""

    def test_none_returns_none(self):
        self.assertIsNone(parse_cell(None, 'str'))
        self.assertIsNone(parse_cell('', 'str'))
        self.assertIsNone(parse_cell('   ', 'str'))

    def test_str_stripped(self):
        self.assertEqual(parse_cell('  hello  ', 'str'), 'hello')

    def test_int(self):
        self.assertEqual(parse_cell(42, 'int'), 42)
        self.assertEqual(parse_cell(42.0, 'int'), 42)
        self.assertEqual(parse_cell('42', 'int'), 42)

    def test_int_invalid(self):
        with self.assertRaises(ValueError):
            parse_cell('not a number', 'int')

    def test_decimal(self):
        self.assertEqual(parse_cell('100.00', 'decimal'), Decimal('100.00'))
        self.assertEqual(parse_cell(100, 'decimal'), Decimal('100.00'))
        self.assertEqual(parse_cell('1,000.50', 'decimal'), Decimal('1000.50'))

    def test_decimal_percent(self):
        # 10% → 0.10
        self.assertEqual(parse_cell('10%', 'decimal', decimal_places=4), Decimal('0.1000'))

    def test_date_formats(self):
        self.assertEqual(parse_cell('2024-01-15', 'date'), date(2024, 1, 15))
        self.assertEqual(parse_cell('2024/01/15', 'date'), date(2024, 1, 15))
        self.assertEqual(parse_cell('2024年01月15日', 'date'), date(2024, 1, 15))

    def test_bool(self):
        self.assertTrue(parse_cell('是', 'bool'))
        self.assertTrue(parse_cell('YES', 'bool'))
        self.assertFalse(parse_cell('否', 'bool'))
        self.assertFalse(parse_cell('no', 'bool'))


# ============================================================
# 合并策略测试
# ============================================================

class MergeStrategyTest(TestCase):

    def test_new_record_skips_empty_fields(self):
        """新建时，空字段不出现在最终数据里。"""
        new = {'name': 'Alice', 'phone': '', 'email': None}
        merged = merge_row(new, None, MergeStrategy.MERGE)
        self.assertEqual(merged, {'name': 'Alice'})

    def test_merge_fills_empty_only(self):
        """MERGE：空字段填新值，非空字段保留原值。"""
        existing = {'name': 'Alice', 'phone': '13800000000', 'email': ''}
        new = {'name': 'Bob', 'phone': '13900000000', 'email': 'a@b.c'}
        merged = merge_row(new, existing, MergeStrategy.MERGE)
        self.assertEqual(merged['name'], 'Alice')    # 保留
        self.assertEqual(merged['phone'], '13800000000')  # 保留
        self.assertEqual(merged['email'], 'a@b.c')   # 填补

    def test_overwrite_replaces_all(self):
        """OVERWRITE：新值覆盖所有字段。"""
        existing = {'name': 'Alice', 'phone': '13800000000'}
        new = {'name': 'Bob', 'phone': '13900000000'}
        merged = merge_row(new, existing, MergeStrategy.OVERWRITE)
        self.assertEqual(merged['name'], 'Bob')
        self.assertEqual(merged['phone'], '13900000000')


# ============================================================
# 模板生成 + 回读循环测试
# ============================================================

class TemplateRoundtripTest(TestCase):
    """模板生成 → 解析回读，验证完整循环可用。"""

    def _make_schema(self):
        return [
            SheetSchema(
                sheet_name='测试表',
                columns=[
                    ColumnSchema(key='name', label='姓名', required=True, max_length=64),
                    ColumnSchema(
                        key='age', label='年龄', type='int',
                    ),
                    ColumnSchema(
                        key='salary', label='月薪', type='decimal',
                        decimal_places=2,
                    ),
                    ColumnSchema(
                        key='status', label='状态', type='enum',
                        choices=[('ACTIVE', '在职'), ('INACTIVE', '离职')],
                    ),
                ],
                example_row={
                    'name': '张三', 'age': 30,
                    'salary': Decimal('15000.00'), 'status': 'ACTIVE',
                },
            ),
        ]

    def test_template_generates_and_parses(self):
        schemas = self._make_schema()
        template_bytes = generate_template_from_schemas(schemas)
        self.assertTrue(len(template_bytes) > 0)

        # 验证模板能被读回
        raw_sheets = read_workbook(template_bytes)
        self.assertEqual(len(raw_sheets), 1)
        self.assertEqual(raw_sheets[0].name, '测试表')
        # 表头应该包含 4 列
        self.assertEqual(raw_sheets[0].header[:4], ['姓名', '年龄', '月薪', '状态'])

    def test_example_row_is_skipped(self):
        """示例行应被 importer 自动跳过。"""
        schemas = self._make_schema()
        template_bytes = generate_template_from_schemas(schemas)

        parsed_list = parse_excel_by_schemas(template_bytes, schemas)
        self.assertEqual(len(parsed_list), 1)
        parsed = parsed_list[0]
        # 模板里有 1 行示例数据，但该行应被跳过
        self.assertEqual(len(parsed.rows), 0)

    def test_export_and_reimport(self):
        """导出的 Excel 能被再次导入（闭环）。"""
        schemas = self._make_schema()
        data = {
            '测试表': [
                {'name': '李四', 'age': 25, 'salary': Decimal('10000.00'), 'status': 'ACTIVE'},
                {'name': '王五', 'age': 40, 'salary': Decimal('20000.00'), 'status': 'INACTIVE'},
            ]
        }
        xlsx_bytes = export_to_excel(data, schemas)
        self.assertTrue(len(xlsx_bytes) > 0)

        parsed_list = parse_excel_by_schemas(xlsx_bytes, schemas)
        parsed = parsed_list[0]
        self.assertEqual(len(parsed.rows), 2)
        self.assertEqual(parsed.rows[0]['name'], '李四')
        self.assertEqual(parsed.rows[0]['age'], 25)
        self.assertEqual(parsed.rows[0]['status'], 'ACTIVE')
        self.assertEqual(parsed.rows[1]['name'], '王五')


# ============================================================
# 错误处理测试
# ============================================================

class ErrorHandlingTest(TestCase):
    """测试解析错误的聚合与定位。"""

    def test_required_field_missing(self):
        """必填字段为空时，产生 ERROR 级问题。"""
        schemas = [
            SheetSchema(
                sheet_name='test',
                columns=[
                    ColumnSchema(key='name', label='姓名', required=True),
                    ColumnSchema(key='note', label='备注'),
                ],
            ),
        ]
        # 构造一个 name 为空的 Excel
        data = {'test': [{'note': '只有备注'}]}
        xlsx_bytes = export_to_excel(data, schemas)

        parsed_list = parse_excel_by_schemas(xlsx_bytes, schemas)
        parsed = parsed_list[0]
        # 错误行被丢弃
        self.assertEqual(len(parsed.rows), 0)
        # 应该有至少 1 条 ERROR
        errors = [i for i in parsed.issues if i.level == IssueLevel.ERROR]
        self.assertGreaterEqual(len(errors), 1)

    def test_invalid_enum_value(self):
        """枚举值非法时报错。"""
        schemas = [
            SheetSchema(
                sheet_name='test',
                columns=[
                    ColumnSchema(
                        key='status', label='状态', type='enum',
                        choices=[('A', '可用'), ('B', '停用')],
                    ),
                ],
            ),
        ]
        # 构造一个枚举值错误的 Excel
        data = {'test': [{'status': 'NOT_EXIST'}]}
        xlsx_bytes = export_to_excel(data, schemas)

        parsed_list = parse_excel_by_schemas(xlsx_bytes, schemas)
        parsed = parsed_list[0]
        errors = [i for i in parsed.issues if i.level == IssueLevel.ERROR]
        self.assertGreaterEqual(len(errors), 1)

    def test_enum_display_name_accepted(self):
        """枚举接受中文 display 也接受 value。"""
        schemas = [
            SheetSchema(
                sheet_name='test',
                columns=[
                    ColumnSchema(
                        key='status', label='状态', type='enum',
                        choices=[('ACTIVE', '在职'), ('INACTIVE', '离职')],
                    ),
                ],
            ),
        ]
        # 两行：一行填 value，一行填 display
        data = {'test': [
            {'status': 'ACTIVE'},
            {'status': '离职'},  # 注意：导出时已转中文；但我们来模拟"用户手填中文"
        ]}
        xlsx_bytes = export_to_excel(data, schemas)

        parsed_list = parse_excel_by_schemas(xlsx_bytes, schemas)
        parsed = parsed_list[0]
        self.assertEqual(len(parsed.rows), 2)
        # 第一行：ACTIVE 的 display 是"在职"，导出也是"在职"，回读时再识别为 ACTIVE
        self.assertEqual(parsed.rows[0]['status'], 'ACTIVE')
        self.assertEqual(parsed.rows[1]['status'], 'INACTIVE')
