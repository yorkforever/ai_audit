# AI Audit MVP · 阶段 1 第 3 段 · 3.1 —— Excel 导入导出框架

本段目标：为 MVP 全局的 Excel 双向流转需求打好基础。一次投入，后续 clients / persons / 6 张卡片 / mapping 等模块全部复用。

**本段完成后的状态：**
- `excel_io/` 模块内部功能完整（读、写、解析、导出、合并策略、模板生成）
- 基础测试（冒烟级）就位
- **尚未对接任何业务**（那是 3.2-3.5 段的工作）
- 通过 `python manage.py test excel_io.tests` 可验证框架本身无 bug

---

## 一、 交付内容

```
excel_io/
├── __init__.py                   ← 公开 API 清单
├── base.py                       ← 核心抽象（ColumnSchema / SheetSchema / ExcelIOBase 等）
├── readers.py                    ← 底层 Excel 读取（xlsx + xls）
├── writers.py                    ← 底层 Excel 写入（带样式）
├── template_generator.py         ← 由 Schema 生成空白模板
├── importer.py                   ← 通用导入解析器
├── exporter.py                   ← 通用导出器
├── merge_strategies.py           ← MERGE / OVERWRITE 策略
└── tests/
    ├── __init__.py
    └── test_base.py              ← 冒烟测试（9 个测试）
```

约 **1500 行代码 + 测试**。

---

## 二、 解压到项目目录

把 zip 里的 `excel_io/` 目录**完整覆盖**到 `D:\01 projects\ai_audit\excel_io\`。

```
D:\01 projects\ai_audit\
├── excel_io\                     ← 覆盖目标
│   ├── __init__.py
│   ├── base.py
│   ├── readers.py
│   ├── ... (共 10 个文件)
│   └── tests\
```

> 注：阶段 1 第 1 段的 `excel_io/` 里只有空的 `models.py` 和 `admin.py`、`apps.py`、`views.py`、`migrations/`。本次解压不会覆盖这些已有文件（文件名不同）。

---

## 三、 验证

### 3.1 运行测试

```powershell
cd "D:\01 projects\ai_audit"
.\venv\Scripts\activate

python manage.py test excel_io.tests
```

**预期输出：**

```
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
.........
----------------------------------------------------------------------
Ran 9 tests in 0.XXXs

OK
Destroying test database for alias 'default'...
```

9 个测试全部通过（. 代表通过，F 代表失败，E 代表错误）。

### 3.2 如果某个测试失败

贴出完整错误信息给我，常见可能是：
- openpyxl 或 xlrd 版本不对
- 日期时区相关问题

---

## 四、 框架的使用示例（下一段 3.2 会用到）

为了让你理解这个框架怎么用，这里给一个**典型用法**（3.2 段的客户档案模块会照这个模式实现）：

```python
# clients/services/client_io.py （3.2 段会实际创建）

from excel_io.base import (
    ColumnSchema, SheetSchema, ExcelIOBase,
    PreviewResult, ImportResult, MergeStrategy,
)
from excel_io.importer import parse_excel_by_schemas
from excel_io.exporter import export_to_excel
from clients.models import Client


class ClientIO(ExcelIOBase):
    
    @property
    def schemas(self) -> list[SheetSchema]:
        return [
            SheetSchema(
                sheet_name='客户档案',
                columns=[
                    ColumnSchema(
                        key='identifier_type', label='标识类型',
                        type='enum', required=True,
                        choices=[('USCC', '统一社会信用代码'), ('ORG_CODE', '组织机构代码'), ('OVERSEAS', '境外企业编号'), ('OTHER', '其他')],
                        width=18,
                        help_text='选择标识编号的类型',
                    ),
                    ColumnSchema(
                        key='identifier', label='标识编号',
                        required=True, max_length=64, width=30,
                        help_text='USCC 为 18 位、组织机构代码为 9 位',
                    ),
                    ColumnSchema(
                        key='legal_name', label='法定全称',
                        required=True, max_length=255, width=40,
                    ),
                ],
                example_row={
                    'identifier_type': 'USCC',
                    'identifier': '91110108XXXXXXXX0X',
                    'legal_name': '示例客户有限公司',
                },
            ),
        ]
    
    def preview_import(self, file_bytes: bytes) -> PreviewResult:
        parsed_list = parse_excel_by_schemas(file_bytes, self.schemas)
        # ... 业务逻辑：检查哪些是新增、哪些是冲突
        # ... 生成 preview_token，把 parsed_rows 存入 session
        # ... 返回 PreviewResult
    
    def commit_import(self, token, strategy):
        # ... 从 session 取 parsed_rows，按 strategy 写入数据库
    
    def export_to_excel(self) -> bytes:
        clients = Client.objects.all().values('identifier_type', 'identifier', 'legal_name')
        return export_to_excel(
            data_by_sheet={'客户档案': list(clients)},
            schemas=self.schemas,
        )
    
    # generate_template 由基类提供默认实现，无需覆盖
```

---

## 五、 关键设计决策

本框架按 20 条决策清单中与 Excel 相关的条款实装：

| 决策编号 | 选择 | 在本框架中的体现 |
|---|---|---|
| 4 | Excel 导入两步流（预览 + 确认） | `preview_import()` 和 `commit_import()` 分离 |
| 5 | 示例行保留 + "示例行，不需要删除"提示 | `writers.py` 的 `EXAMPLE_HINT_TEXT` + importer 自动跳过 |
| 5 | 列名用中文 | `ColumnSchema.label` |
| A | Schema 独立定义 | 不依赖 Django Model 的 `verbose_name` |

---

## 六、 框架的能力边界

### ✅ 支持的数据类型

- `str` / `text`（字符串、长文本）
- `int`（整数）
- `decimal`（小数，默认 2 位；可按列配置）
- `date`（日期，支持多种中文格式）
- `datetime`（日期时间）
- `bool`（布尔，接受 "是/否/yes/no/true/false/1/0"）
- `enum`（枚举，接受 value 或中文 display）

### ✅ 支持的 Excel 能力

- **读**：xlsx（openpyxl）、xls（xlrd 1.2.0）
- **写**：xlsx（带表头样式、列宽、批注、冻结首行、边框）
- **容错**：列顺序可乱、多余列自动忽略、缺少列按 required 判定 WARNING / ERROR
- **千分位**：`"1,000.50"` 自动解析为 `Decimal('1000.50')`
- **百分号**：`"10%"` 自动解析为 `Decimal('0.10')`（decimal 类型）

### ❌ 暂不支持

- 合并单元格（表头行不能合并）
- 多级表头（只支持单行表头）
- 公式（写入时不支持，读取时 `data_only=True` 读缓存值）
- 图片 / 图表（读取时会被 openpyxl 忽略，写入时不支持）

这些能力在 MVP 阶段用不到。TB 解析（阶段 3）有独立的更强大的解析引擎，不走本框架。

---

## 七、 常见问题

### Q1: 运行测试时报 `ModuleNotFoundError: No module named 'excel_io'`

确认 `settings.py` 的 `INSTALLED_APPS` 里有 `'excel_io'`。这应该是阶段 1 第 1 段已配置的。

### Q2: 测试报 `xlrd` 相关错误

确认 `xlrd==1.2.0` 已安装（阶段 0 的 requirements.txt 锁定的版本）。执行：

```powershell
pip show xlrd
```

应该显示 Version: 1.2.0。如果不是，执行：

```powershell
pip install xlrd==1.2.0 --index-url https://pypi.org/simple/
```

### Q3: 生成的 Excel 中文乱码

确认 `writers.py` 的 `HEADER_FONT` 用的是 `微软雅黑`（我已经设置）。如果乱码，可能是打开 Excel 的环境字体问题，不是框架 bug。

### Q4: 我想加一种新的数据类型（比如"手机号"）

MVP 阶段不需要。未来扩展方式：在 `readers.py` 的 `parse_cell()` 里加一个 `elif col_type == 'phone':` 分支，并在 `base.py` 的 `ColumnSchema.type` 注释里补充。

---

## 八、 本阶段结束后提交代码

```powershell
git status
git add .
git commit -m "[stage-1-part-3.1] Excel 导入导出框架：Schema 定义 + 读写 + 合并策略 + 测试"
git tag -a v0.4-stage-1-part-3.1 -m "阶段 1 第 3 段 · 3.1 段：Excel IO 框架"

git log --oneline | head -5
git tag
```

---

## 九、 下一步

**阶段 1 第 3 段 · 3.2 段：客户档案完整 CRUD + 导入导出**

将做的事:
- `clients/services/client_io.py` —— 实装 `ClientIO` 类（继承 `ExcelIOBase`）
- `clients/forms.py` —— `ClientForm` 基于 ModelForm
- `clients/views.py` —— 替换占位页为真实列表页 + 新建/编辑抽屉
- `clients/urls.py` —— 补充 CRUD + import/export 路由
- `templates/clients/` —— list.html、_form.html、_row.html、_import_preview.html

**预估工期 1 天**。完成后你将看到**第一个真正可用的业务模块**。
