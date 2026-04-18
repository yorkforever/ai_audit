"""
AI Audit MVP 业务异常基类。

所有业务代码抛出的异常都应继承 AuditSystemError，
并带有 error_code 便于前端统一展示、日志过滤、监控告警。

错误码规则: MVP-{MODULE}-{SEQ}
  - MODULE: CLIENT / PERSON / ENG / TB / MAP / WP / RPT / ADJ / IO / SYSTEM
  - SEQ: 三位数字，从 001 开始

示例:
  MVP-TB-001  = TB 模块第 1 号错误（无法定位表头）
  MVP-WP-003  = 底稿模块第 3 号错误（槽位类型不支持）
"""
from typing import Any


class AuditSystemError(Exception):
    """所有业务异常的基类。"""
    error_code: str = 'MVP-SYSTEM-000'
    user_message: str = '系统错误'

    def __init__(self, message: str = '', detail: dict[str, Any] | None = None):
        self.detail = detail or {}
        super().__init__(message or self.user_message)

    def to_dict(self) -> dict[str, Any]:
        return {
            'error_code': self.error_code,
            'message': self.user_message,
            'detail': self.detail,
            'traceback': str(self),
        }


# ============================================================
# 客户模块错误
# ============================================================
class ClientIdentifierDuplicateError(AuditSystemError):
    error_code = 'MVP-CLIENT-001'
    user_message = '客户标识已存在'


class ClientIdentifierInvalidError(AuditSystemError):
    error_code = 'MVP-CLIENT-002'
    user_message = '客户标识格式不正确'


# ============================================================
# 项目模块错误
# ============================================================
class EngagementNoConflictError(AuditSystemError):
    error_code = 'MVP-ENG-001'
    user_message = '项目编号已存在'


class CardTypeInvalidError(AuditSystemError):
    error_code = 'MVP-ENG-002'
    user_message = '卡片类型无效'


# ============================================================
# TB 模块错误
# ============================================================
class HeaderNotFoundError(AuditSystemError):
    error_code = 'MVP-TB-001'
    user_message = '无法在前 30 行定位到 TB 表头'


class UnsupportedFormatError(AuditSystemError):
    error_code = 'MVP-TB-002'
    user_message = '不支持的文件格式，仅支持 xlsx / xls'


class ColumnNotMappedError(AuditSystemError):
    error_code = 'MVP-TB-003'
    user_message = 'TB 必需列未能识别（期初/期末/借方/贷方/科目）'


# ============================================================
# 映射引擎错误
# ============================================================
class MappingAmbiguousError(AuditSystemError):
    error_code = 'MVP-MAP-001'
    user_message = '映射存在歧义，历史记忆与当前名称差异过大'


# ============================================================
# 底稿模块错误
# ============================================================
class SlotNotFoundError(AuditSystemError):
    error_code = 'MVP-WP-001'
    user_message = '模板槽位未找到'


class SlotTypeUnsupportedError(AuditSystemError):
    error_code = 'MVP-WP-002'
    user_message = '槽位类型不支持'


class TemplateFileMissingError(AuditSystemError):
    error_code = 'MVP-WP-003'
    user_message = '模板物理文件缺失'


# ============================================================
# 报告模块错误
# ============================================================
class ReportTemplateRenderError(AuditSystemError):
    error_code = 'MVP-RPT-001'
    user_message = '报告模板渲染失败'


# ============================================================
# 调整分录错误
# ============================================================
class AJEAccountNotMatchedError(AuditSystemError):
    error_code = 'MVP-ADJ-001'
    user_message = 'AJE 科目无法匹配到当前 TB'


# ============================================================
# Excel 导入导出错误
# ============================================================
class ExcelSchemaInvalidError(AuditSystemError):
    error_code = 'MVP-IO-001'
    user_message = 'Excel 结构与模板不符'


class ExcelParsingError(AuditSystemError):
    error_code = 'MVP-IO-002'
    user_message = 'Excel 解析失败'
