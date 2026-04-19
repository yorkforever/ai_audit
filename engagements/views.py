"""engagements 模块视图。阶段 1 第 2 段仅占位页。"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def engagement_list_view(request):
    """审计项目占位页。阶段 1 第 3 段替换为真实列表页。"""
    context = {
        'module_name': '审计项目',
        'module_icon': '📊',
        'module_tagline': 'PM 的核心工作台：项目立项、风险评估、TB 处理、底稿生成、报告出具',
        'eta': '阶段 1 第 3 段起陆续实装（完整闭环到阶段 7）',
        'features': [
            '项目立项：选择客户、期间、会计制度、指派项目经理',
            '自动生成项目编号与命名',
            '建档时锁定客户名称快照（永久留痕）',
            '6 张风险评估卡片（含关联方、重要性水平）',
            '卡片内容支持 Excel 双向导入导出',
            'TB 上传 + 四级映射引擎 + 在线审核',
            '明细账上传（支持按科目拆分批次）',
            '底稿模板批量填充与 ZIP 导出',
            '回传底稿的 AJE 自动提取',
            '试算平衡表（EB）自动计算',
            '一键生成审计报告 Word 初稿',
            '跨项目克隆（连续审计场景）',
        ],
        'admin_hint': '此模块在开发完成前，可在 Django Admin 中手动创建测试项目。',
    }
    return render(request, 'partials/_placeholder.html', context)
