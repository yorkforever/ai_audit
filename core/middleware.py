"""
请求级中间件：统一业务异常处理。
"""
import logging

from django.http import JsonResponse
from django.template.response import TemplateResponse
from django.template.loader import get_template, TemplateDoesNotExist

from .exceptions import AuditSystemError

logger = logging.getLogger(__name__)


class ErrorCodeMiddleware:
    """统一捕获 AuditSystemError，返回结构化响应。
    
    - HTMX 请求 → 返回带错误码的 HTML 片段
    - 普通请求 → 返回 JSON
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_exception(self, request, exception):
        if not isinstance(exception, AuditSystemError):
            return None

        logger.warning(
            f'业务异常 [{exception.error_code}]: {exception} '
            f'| path={request.path} user={request.user}'
        )

        context = {'error': exception.to_dict()}

        # HTMX 请求：返回 HTML 片段
        if getattr(request, 'htmx', False):
            try:
                return TemplateResponse(
                    request, 'partials/_error.html',
                    context, status=400,
                )
            except TemplateDoesNotExist:
                # 模板还没创建（MVP 早期），降级为 JSON
                return JsonResponse(context, status=400)

        # 普通请求：JSON 响应
        return JsonResponse(context, status=400)
