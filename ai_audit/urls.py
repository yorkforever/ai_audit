"""
AI Audit MVP - URL 根配置
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.http import HttpResponse
from django.urls import path


def home_view(request):
    """临时首页。阶段 1 会替换为真正的首页。"""
    return HttpResponse(
        '<h1 style="font-family: sans-serif; padding: 2em;">'
        '你好，AI Audit'
        '</h1>'
        '<p style="font-family: sans-serif; padding: 0 2em;">'
        '阶段 0 完成。访问 <a href="/admin/">管理后台</a>。'
        '</p>'
    )


urlpatterns = [
    path('', home_view, name='home'),
    path('admin/', admin.site.urls),
]

# 开发环境下的媒体文件服务
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
