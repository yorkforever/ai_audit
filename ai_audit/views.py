"""
项目级视图：首页、模板库聚合入口。
"""
from datetime import date

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def home_view(request):
    """首页（方案 B：简单欢迎页）。"""
    context = {
        'today': date.today(),
        'debug': settings.DEBUG,
    }
    return render(request, 'home.html', context)


@login_required
def templates_hub_view(request):
    """模板库聚合入口（做法 X：一个顶级入口，内部未来用 Tab 分底稿/报告）。
    
    阶段 1 第 2 段：仅占位页，介绍本模块将包含两种模板。
    阶段 5：实装底稿模板管理（Tab 1）。
    阶段 7：实装报告模板管理（Tab 2）。
    """
    context = {
        'module_name': '模板库',
        'module_icon': '📋',
        'module_tagline': '底稿模板与报告模板的统一管理中心',
        'eta': '阶段 5（底稿模板）· 阶段 7（报告模板）',
        'features': [
            '底稿模板上传（Excel 格式，含 {{槽位}} 标记）',
            '报告模板上传（Word 格式，含 Jinja2 标记）',
            '自动解析模板中的槽位清单',
            '模板按索引号组织（A1 / B1 / C1 ...）',
            '按会计制度分类（CAS / SME）',
            '模板启用 / 停用切换',
            'Tab 切换底稿模板 / 报告模板',
        ],
        'admin_hint': '此模块在开发完成前，可在 Django Admin 中手动上传模板文件（路径：templates_wp / templates_rpt）。',
    }
    return render(request, 'partials/_placeholder.html', context)
