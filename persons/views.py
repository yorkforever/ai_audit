"""persons 模块视图。阶段 1 第 2 段仅占位页。"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def person_list_view(request):
    """人员花名册占位页。阶段 1 第 3 段替换为真实列表页。"""
    context = {
        'module_name': '人员花名册',
        'module_icon': '👥',
        'module_tagline': '事务所员工的统一花名册',
        'eta': '阶段 1 第 3 段',
        'features': [
            '员工档案的手动新建与编辑',
            'Excel 批量导入（从事务所 HR 系统导出的花名册直接导入）',
            '员工清单的 Excel 导出',
            '按员工编号、姓名、手机号搜索',
            '标记"项目经理"身份（可被指派为项目 PM）',
            '在职 / 离职状态管理',
            '合伙人 / 质控合伙人（EQR）标记（V2 使用）',
        ],
        'admin_hint': '此模块在开发完成前，可在 Django Admin 中手动管理人员数据。',
    }
    return render(request, 'partials/_placeholder.html', context)
