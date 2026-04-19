"""
AI Audit MVP - 根 URL 配置

一级路由层级：
  /                       → 首页（欢迎页）
  /admin/                 → Django Admin（开发调试用）
  /accounts/login/        → 登录
  /accounts/logout/       → 登出
  /clients/               → 客户档案
  /persons/               → 人员花名册
  /engagements/           → 审计项目
  /templates/             → 模板库（聚合底稿 + 报告模板）

项目详情页内的子路由（TB / 明细账 / 底稿 / AJE / 报告）
挂在 /engagements/<id>/... 下，由 engagements app 管理（阶段 1 第 3 段起逐步实装）。
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from . import views


# 模板库 hub 的子 URL（带 namespace 方便模板反解）
templates_hub_patterns = (
    [
        path('', views.templates_hub_view, name='index'),
        # 阶段 5 扩展：path('wp/', ..., name='wp_list')
        # 阶段 7 扩展：path('rpt/', ..., name='rpt_list')
    ],
    'templates_hub',
)


urlpatterns = [
    # 首页
    path('', views.home_view, name='home'),

    # Django Admin
    path('admin/', admin.site.urls),

    # 认证
    path(
        'accounts/login/',
        auth_views.LoginView.as_view(template_name='registration/login.html'),
        name='login',
    ),
    path(
        'accounts/logout/',
        auth_views.LogoutView.as_view(template_name='registration/logged_out.html'),
        name='logout',
    ),

    # 业务模块
    path('clients/', include('clients.urls')),
    path('persons/', include('persons.urls')),
    path('engagements/', include('engagements.urls')),

    # 模板库（聚合入口）
    path('templates/', include(templates_hub_patterns)),
]

# 开发环境下的静态/媒体文件服务
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
