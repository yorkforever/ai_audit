"""
clients 模块视图。阶段 1 第 2 段仅占位页。
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def client_list_view(request):
    """客户档案占位页。阶段 1 第 3 段替换为真实列表页。"""
    context = {
        'module_name': '客户档案',
        'module_icon': '📁',
        'module_tagline': '维护事务所的全部客户主数据',
        'eta': '阶段 1 第 3 段',
        'features': [
            '客户档案的手动新建与编辑',
            '基于 Excel 模板的批量导入（USCC / 组织机构代码 / 境外编号）',
            '客户清单的 Excel 导出',
            '按法定名称、标识编号搜索',
            '三证合一前的旧组织机构代码搜索穿透（V2 增强）',
            '客户名称变更的举证留痕（V2 增强）',
            '按客户查看历史项目关联',
        ],
        'admin_hint': '此模块在开发完成前，可在 Django Admin 中手动管理客户数据。',
    }
    return render(request, 'partials/_placeholder.html', context)
