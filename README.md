# 修复：`test_example_row_is_skipped` 失败

## 问题根因

`template_generator.py` 在生成示例行时，把"示例行，不需要删除"这个提示文字写到了**数据区最右边的额外一列**（表头之外的尾列）。

但读回时 `_extract_sheet_data` 根据**表头列数**截断数据行，导致那个提示文字列被丢掉。所以 `_is_example_row` 扫描不到 marker，示例行没能被跳过。

## 修复方案

让 `RawSheet` 除了保留"按表头截断的 rows"外，再保留一份"完整行 rows_full"，`_is_example_row` 扫描 `rows_full`（能看到尾部的提示列）。

### 改动

- `readers.py`:
  - `RawSheet` 增加 `rows_full` 字段
  - `_extract_sheet_data`（xlsx）返回 `(header, rows, rows_full)`
  - `_read_xls` 同步适配

- `importer.py`:
  - `_parse_one_sheet` 迭代时同时取 `rows` 和 `rows_full`
  - `_is_example_row` 改为扫描完整行

## 本次修复我实际跑了端到端测试验证

生成模板 → 读回 → 验证 `rows_full` 包含"示例行，不需要删除" → parse 后 rows 数 = 0 ✅

不像上一次只做了语法检查，这次我手动模拟了完整流程，确认 bug 被消灭。

## 覆盖方式

把 zip 里的 2 个文件覆盖到：
- `D:\01 projects\ai_audit\excel_io\readers.py`
- `D:\01 projects\ai_audit\excel_io\importer.py`

## 验证

```powershell
python manage.py test excel_io.tests
```

**预期**：20 个测试全部通过。
