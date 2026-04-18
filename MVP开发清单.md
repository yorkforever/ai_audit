# AI Audit · MVP 开发清单

---

## 文档元数据

*   **文档版本：** v1.0
*   **最后更新：** 2026-04-18
*   **文档定位：** 单人 + AI 协助开发模式的 MVP 实施手册
*   **配套文档：**
    *   《AI Audit 产品设计与技术方案文档》（工程文档，2500 行）—— 目标产品全景，MVP 所做是其子集
    *   《AI Audit 产品战略、营销与运营方案》（战略文档）—— 商业与运营层设计
*   **本文档定位：** 按阶段组织的开发操作手册，单人 + AI 协作模式下的 MVP 实施指南。

---

## 零、 阅读指南

### 0.1 谁应该读这份文档

本文档面向**独立开发者**（你）。它不是传统意义的"需求文档"或"技术设计文档"，而是一份**操作手册** —— 你每次开发一个模块时翻到对应章节，按步骤实施。

### 0.2 怎么读这份文档

*   **第一次通读**：读完第一部分至第三部分（定位、选型、数据模型），建立整体认知。
*   **开发时**：翻到对应阶段的章节（第四部分），按任务列表逐步执行。
*   **疑惑时**：通过"与工程文档的映射"（附录）定位到工程文档的详细章节，获取背景。
*   **协作 AI 时**：把相关章节作为上下文提供给 AI，确保 AI 按本文档规约写代码。

### 0.3 开发模式与风险

| 维度 | 说明 |
|---|---|
| **开发者** | 独立开发 |
| **协作方式** | 模式 A：你主导，AI 写代码片段 |
| **时间约束** | 无硬约束，以完整度为优先 |
| **主要风险** | 各模块风格漂移 → **本文档第二部分的代码规约强制统一** |
|  | 数据模型中途返工 → **第三部分的数据模型一次定死** |
|  | 碎片化开发失去整体感 → **第四部分按"端到端切片"组织** |

### 0.4 状态徽章

*   🟢 **MVP**：必做，Demo 核心依赖
*   🟡 **最小可用**：做但可以粗糙
*   🔵 **延后**：MVP 阶段不做，文档中仅留出接口位置
*   ⭐ **Demo 亮点**：演示时的高光时刻

---

## 一、 MVP 定位与边界

### 1.1 MVP 的目标

**Demo 阶段向潜在买家验证产品可靠性**：通过一次现场演示，让买家相信这个系统能解决他们的实际痛点，从而愿意签约试用或付费。

### 1.2 Demo 的五个"魔法时刻"

Demo 的威力不在功能多，而在**有让买家眼前一亮的瞬间**。MVP 的所有开发工作，优先级都服从于以下五个时刻的完美呈现：

| # | 魔法时刻 | 对应功能 | 优先级 |
|---|---|---|---|
| ① | **拖入乱糟糟的 TB → 2 秒自动映射 80%** | TB 解析 + 四级映射引擎 | ⭐⭐⭐ |
| ② | **一键从 Excel 导入 6 张卡片** | Excel 导入导出框架 + 卡片模块 | ⭐⭐ |
| ③ | **底稿批量生成 → 打开一看系统已填 80%** | 底稿模板管理 + 槽位填充引擎 | ⭐⭐⭐ |
| ④ | **回传底稿 → 系统自动提取 AJE → 瞬间生成 EB** | AJE 提取器 + 试算平衡表 | ⭐⭐ |
| ⑤ | **一键生成审计报告 Word 初稿** | 报告模板 + docxtpl 填充 | ⭐⭐ |

还有一个加分项：
*   ⭐ **跨项目克隆（连续审计场景）**：首次 Demo 可以跳过，等签约后第二年演示

这五个瞬间的实现质量决定 Demo 成败，**其他所有工作（登录、卡片维护、权限…）都是为了让这五个瞬间能跑起来的骨架**。

### 1.3 MVP 业务闭环

```
【准备阶段 - 可用种子数据预置】
    ① 客户档案 Excel 批量导入
    ② 人员花名册 Excel 批量导入
    ③ 底稿模板上传 + 人工槽位标注（2-3 份）
    ④ 报告模板上传 + 人工槽位标注（1 份）
    
【项目启动阶段】
    ⑤ 业务创建（选客户、期间、会计制度、项目经理）
    ⑥ 跨项目克隆（连续审计客户；MVP 初期可跳过） ⭐
    ⑦ 6 张风险评估卡片填写
        · 手工在线填写
        · 或 Excel 导入填写（⭐ Demo 亮点 ②）
    
【数据准备阶段】
    ⑧ TB 上传 + 自动解析（⭐ Demo 亮点 ①）
    ⑨ 四级映射引擎自动执行
    ⑩ PM 审核映射 + 手工处理黄色项
    ⑪ TB 映射入库固化
    ⑫ 明细账上传 + 入库
    
【底稿生成阶段】 ⭐ Demo 亮点 ③
    ⑬ PM 勾选要生成的底稿（多选）
    ⑭ 系统按槽位填充（从 TB 审定数据 + 明细账聚合）
    ⑮ 批量导出 ZIP 包
    
    ❌【PM 线下分发给助理 → 助理 Excel 填写 → PM 线下收集】系统不涉及
    
【底稿回传与 AJE 提取阶段】 ⭐ Demo 亮点 ④
    ⑯ PM 批量上传填好的底稿（ZIP 或多文件）
    ⑰ 系统扫描回传底稿的"标准化调整分录区"
    ⑱ 自动提取 AJE / RJE 入库
    ⑲ PM 审核提取结果，确认生效
    
【审定与报告阶段】 ⭐ Demo 亮点 ⑤
    ⑳ 试算平衡表 EB 生成（未审数 ± AJE = 审定数）
    ㉑ 基于审定数据生成主表
    ㉒ 报告模板填充 → Word 审计报告初稿
```

### 1.4 MVP 明确不做的清单

将工程文档中以下内容**全部砍掉**，MVP 阶段不实现：

**权限与安全相关（全砍）：**
*   L0/L1/L2/L3 四级权限 → 全员单一角色（PM/Admin 合一）
*   双 L1 会签、L0 应急解冻通道
*   TOTP 二次认证
*   登录失败锁定、异地登录告警
*   首次登录强制改密 + 密码历史栈 + 密码过期策略
*   Argon2id 密码 Hash → 使用 Django 默认 PBKDF2
*   硬件指纹 + 离线许可证
*   授权到期检查
*   PostgreSQL Row-Level Security
*   多租户隔离

**监管与合规相关（全砍）：**
*   AuditLog 完整实现 → 仅对归档、删除记录简单日志
*   AuditLog 哈希链
*   监管检查导出包
*   归档锁定状态机 + 解锁审批流
*   60 天归档提醒定时任务
*   客户名称变更举证附件
*   数据销毁证明

**质量控制相关（全砍）：**
*   EQR 质控合伙人角色
*   三级复核制度
*   项目交接流程
*   合伙人复核签字闭环

**中台能力相关（MVP 阶段简化）：**
*   数据魔方与 Materialized View → 不做，底稿聚合用 SQL 直接计算
*   抽样引擎 → 不做，连模型预留都不做
*   外币折算引擎 → 不做，假设 Demo 客户都是 CNY 本位币
*   合并报表分级识别 → 不做，假设 Demo 客户都是单体报表
*   表结法/账结法容错 → 不做，假设账结法
*   合并审计的抵销逻辑 → 明确不支持

**集成相关（全砍）：**
*   SSO 集成（SAML / OIDC / LDAP）
*   HR 系统同步
*   CRM 系统同步
*   企业微信 / 钉钉机器人通知
*   邮件集成
*   网盘集成（WPS / 金山 / 钉钉文件）
*   客户端协作门户

**运维相关（MVP 阶段简化）：**
*   MinIO / OSS 对象存储 → 本地磁盘
*   Celery + Redis 异步任务 → 同步执行
*   Prometheus + Grafana 监控 → Django 日志文件
*   Sentry 错误聚合 → 不装
*   完整备份与灾备演练 → 手工 `sqlite3 .backup` 就行

**商业化相关（全砍）：**
*   PlanConfig 套餐配置 → 全员 Enterprise 版
*   试用期管理、项目标记（TRIAL/DEMO）
*   模块功能开关装饰器 `@feature_gate`
*   授权到期提醒

**字典与准则相关（MVP 阶段简化）：**
*   字典热更新 + 版本化管理 → 硬编码为 Python 常量
*   `TenantStandardLineOverride` 租户级标准项目覆写 → 不做
*   SME 会计准则（49 项） → 只做 CAS 91 项
*   IFRS / HK GAAP → 架构预留字段但不做
*   国际化 i18n → 中文写死

**客户服务相关（全砍）：**
*   FeedbackTicket 工单系统 → 微信群沟通
*   远程支持 / 影子登录 → 不做

**测试与工程治理（MVP 阶段简化）：**
*   完整的 pytest + fixture 体系 → 关键模块做集成测试
*   CI / CD 流水线 → 本地手动运行
*   ADR 决策文档机制 → 不做
*   代码 Review 流程 → 不适用（单人开发）

---

## 二、 技术选型与代码规约

### 2.1 技术栈（MVP 简化版）

| 层 | 选型 | 版本 | 备注 |
|---|---|---|---|
| **语言** | Python | 3.11+ | `match` 语法、类型注解完备性 |
| **Web 框架** | Django | 5.x | Admin 现成可用，ORM 完整 |
| **数据库** | SQLite | 内置 | Demo 前视情况切换 PostgreSQL |
| **前端骨架** | HTMX | 2.x | 局部刷新，对 AI 写代码友好 |
| **前端交互** | Alpine.js | 3.x | 轻量 JS，用于简单前端状态 |
| **样式** | Tailwind CSS | 3.x | 本地构建，不走 CDN |
| **Excel 读取** | pandas | latest | TB / 明细账的数据处理 |
| **Excel 读取兼容** | xlrd 1.2.0 | **锁定版本** | 老版 `.xls` 必需，不要升级 |
| **Excel 写入** | openpyxl | latest | 底稿模板填充，保留格式 |
| **Word 写入** | docxtpl | latest | 报告模板填充（基于 python-docx + Jinja2） |
| **部署方式** | `python manage.py runserver` | - | MVP 阶段直接跑 Django 开发服务器 |
| **异步任务** | 无 → 全同步 | - | Demo 文件不大，不引入 Celery |
| **文件存储** | 本地磁盘 `/media/` | - | 不引入 MinIO |

### 2.2 项目目录结构

```
ai_audit/
├── manage.py
├── requirements.txt
├── .env                       # 环境变量（SECRET_KEY 等）
├── .gitignore
├── README.md                  # 运行说明
│
├── ai_audit/                  # Django 项目配置
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── core/                      # 核心共用模块
│   ├── models.py              # BaseModel 抽象基类
│   ├── utils.py               # 通用工具函数
│   ├── decorators.py          # 装饰器
│   └── exceptions.py          # 异常基类与错误码
│
├── clients/                   # 客户档案模块
│   ├── models.py              # Client
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── services/              # 业务逻辑（非视图）
│       └── client_io.py       # 客户档案的 Excel 导入导出
│
├── persons/                   # 人员花名册模块
│   ├── models.py              # PersonPool
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── services/
│       └── person_io.py
│
├── engagements/               # 项目与卡片模块
│   ├── models.py              # Engagement, EngagementCard, RelatedPartyEntry, MaterialityConfig
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── services/
│   │   ├── card_io.py         # 6 张卡片的 Excel 导入导出
│   │   └── clone_engine.py    # 跨项目克隆引擎
│   └── cards/                 # 每张卡片一个子模块
│       ├── card1_overview.py
│       ├── card2_team.py
│       ├── card3_agreement.py
│       ├── card4_profile.py
│       ├── card5_related_parties.py
│       └── card6_materiality.py
│
├── tb/                        # TB 模块
│   ├── models.py              # ImportBatch, TBLine
│   ├── views.py
│   ├── urls.py
│   ├── parsers/               # TB 解析引擎
│   │   ├── header_scanner.py
│   │   ├── synonym_mapper.py
│   │   ├── total_row_filter.py
│   │   ├── merged_header_flattener.py
│   │   ├── hierarchy_inferrer.py
│   │   └── tb_parser.py       # 总入口
│   └── services/
│       └── mapping_engine.py  # 四级映射引擎
│
├── standards/                 # 标准底稿科目模块
│   ├── models.py              # StandardLine
│   ├── views.py
│   └── fixtures/
│       └── cas_91_lines.json  # 91 项 CAS 数据
│
├── mapping/                   # 映射记忆模块
│   ├── models.py              # AccountMapping
│   └── services/
│
├── vouchers/                  # 明细账模块
│   ├── models.py              # VoucherLine
│   ├── views.py
│   ├── parsers/
│   │   └── voucher_parser.py
│   └── services/
│       └── voucher_aggregator.py  # 为底稿填充做数据聚合（前五大、账龄等）
│
├── templates_wp/              # 底稿模板模块（命名避免与 Django templates 冲突）
│   ├── models.py              # WorkingPaperTemplate, TemplateSlot
│   ├── views.py
│   ├── services/
│   │   ├── slot_parser.py     # 读取模板识别 {{槽位}}
│   │   ├── template_filler.py # 填充引擎
│   │   └── batch_generator.py # 批量生成 + ZIP 打包
│   └── media_templates/       # 上传的模板物理文件
│
├── templates_rpt/             # 报告模板模块
│   ├── models.py              # ReportTemplate
│   ├── views.py
│   └── services/
│       └── report_filler.py   # docxtpl 填充引擎
│
├── adjustments/               # 审计调整模块
│   ├── models.py              # AdjustmentEntry
│   ├── views.py
│   ├── services/
│   │   ├── aje_extractor.py   # 从回传底稿提取 AJE
│   │   └── eb_generator.py    # 试算平衡表生成
│
├── dicts/                     # 字典数据（硬编码）
│   ├── synonyms.py            # 600 条同义词
│   ├── keywords.py            # 150 条关键词
│   └── code_prefixes.py       # 编码前缀映射
│
├── excel_io/                  # Excel 导入导出基础框架
│   ├── base.py                # ExcelIOBase 抽象基类
│   ├── importer.py            # 通用导入器
│   ├── exporter.py            # 通用导出器
│   └── merge_strategies.py    # 合并策略（覆盖 / 合并）
│
├── templates/                 # Django HTML 模板
│   ├── base.html
│   ├── partials/              # HTMX 片段模板
│   │   ├── _nav.html
│   │   ├── _form.html
│   │   └── _error.html
│   ├── clients/
│   ├── engagements/
│   ├── tb/
│   └── ...
│
├── static/                    # 静态资源
│   ├── src/
│   │   └── input.css          # Tailwind 源文件
│   ├── dist/
│   │   └── output.css         # Tailwind 构建产物
│   └── vendor/
│       ├── htmx.min.js
│       └── alpine.min.js
│
├── media/                     # 用户上传文件
│   ├── tb_uploads/
│   ├── voucher_uploads/
│   ├── template_uploads/
│   ├── generated_wp/          # 生成的底稿
│   ├── generated_rpt/         # 生成的报告
│   └── wp_uploads_returned/   # 助理回传的底稿
│
├── seeds/                     # 种子数据脚本
│   ├── seed_standard_lines.py
│   ├── seed_demo_clients.py
│   └── seed_demo_engagement.py
│
└── tests/
    ├── integration/
    │   ├── test_tb_parsing.py
    │   ├── test_mapping_engine.py
    │   └── test_template_filling.py
    └── fixtures/              # 真实 TB 样本等
```

### 2.3 代码规约（AI 协作时反复引用这一节）

#### 2.3.1 命名规约

*   **模型名（Django Model）**：PascalCase，如 `Client`、`Engagement`、`TBLine`
*   **数据库表名**：默认使用 Django 的 `app_modelname` 小写蛇形
*   **视图函数/类**：`xxx_view`（函数）或 `XxxView`（类）
*   **URL 名称**：蛇形，如 `client_list`、`engagement_create`
*   **Service 类 / 函数**：动词 + 名词，如 `MappingEngine`、`generate_eb()`
*   **文件路径**：蛇形，全小写
*   **HTML 模板文件**：蛇形，下划线开头表示 partial，如 `_card_form.html`
*   **Python 变量**：蛇形，类型注解完备
*   **常量**：全大写蛇形，如 `MAX_HEADER_SCAN_ROWS = 30`

#### 2.3.2 代码风格

*   **格式化工具**：**Black**（行宽 100）+ **Ruff**（lint）—— 每次 AI 写完代码自己用 `black` 跑一遍
*   **类型注解**：**强制**。所有函数签名、类属性必须有类型注解
*   **Docstring**：每个公共函数、类必须有 docstring，格式用 **Google 风格**：
    ```python
    def parse_tb(file_path: str) -> ParseResult:
        """解析 TB Excel 文件。
        
        Args:
            file_path: TB 文件在媒体目录的相对路径。
        
        Returns:
            ParseResult dataclass，包含解析行、诊断信息。
        
        Raises:
            HeaderNotFoundError: 前 30 行未定位到表头。
        """
    ```
*   **Import 顺序**：标准库 → 第三方 → Django → 本项目，用空行分组

#### 2.3.3 错误处理规约

*   **业务异常基类**：所有业务异常继承 `core.exceptions.AuditSystemError`
*   **错误码**：所有用户可见错误必须带错误码，格式 `MVP-模块-序号`，如 `MVP-TB-001`
*   **视图层统一捕获**：`core/middleware.py` 统一处理业务异常，返回带错误码的 JSON 或 HTML
*   **不捕获裸 Exception**：禁止 `except:` 和 `except Exception:`（除非在最顶层记录日志）

#### 2.3.4 日志规约

*   **标准库 `logging`**，不用 print
*   **日志级别**：
    *   DEBUG：开发调试
    *   INFO：业务关键动作（上传成功、解析完成、报告生成）
    *   WARNING：可恢复异常（格式略有不规范等）
    *   ERROR：未捕获异常、外部服务失败
*   **日志格式**：`[时间戳] [级别] [模块] 消息`
*   **日志输出**：`logs/ai_audit.log`，按天滚动

#### 2.3.5 数据库约束

*   **所有模型继承 `core.models.BaseModel`**（提供 `created_at` / `updated_at` 等）
*   **金额字段统一**：`DecimalField(max_digits=18, decimal_places=2)`
*   **比率字段**：`DecimalField(max_digits=5, decimal_places=4)`
*   **主键**：默认 Django 自增 `BigAutoField`
*   **所有外键明确 `on_delete`**，不能省略
*   **索引**：需要筛选、排序的字段加 `db_index=True`

#### 2.3.6 Django 最佳实践

*   **不使用 Function Based View 做复杂逻辑** —— 业务逻辑放 `services/` 里，视图只做请求/响应
*   **表单校验用 `Form` 或 `ModelForm`**，不在视图手写校验
*   **URL 命名空间**：每个 app 用 `app_name = 'xxx'`，URL 反解用 `{% url 'xxx:yyy' %}`
*   **模板继承**：所有页面继承 `base.html`
*   **HTMX 规约**：
    *   请求：`hx-get` / `hx-post` 指向返回 partial 的 URL
    *   响应：视图返回渲染好的 partial HTML 片段（不是 JSON）
    *   Partial 命名：`_xxx.html`（下划线开头）
    *   错误反馈：失败的 HTMX 响应用 `_error.html` + 4xx 状态码

#### 2.3.7 文件与路径

*   **上传文件**：按模块分目录，文件名加时间戳防冲突
*   **禁止硬编码路径**：全部走 `settings.MEDIA_ROOT` 或 `settings.BASE_DIR`
*   **禁止使用绝对路径**：跨平台考虑

### 2.4 AI 协作规约（你每次向 AI 提 Prompt 时的原则）

#### 2.4.1 Prompt 基本框架

```
【上下文】
项目：AI Audit MVP
当前模块：[模块名]
相关数据模型：[附上 Model 代码片段]
相关代码规约：[粘贴 2.3 中对应的小节]

【任务】
[具体要做什么]

【输入】
[输入数据结构 / 示例]

【输出】
[期望输出 / 返回值]

【约束】
- 遵守本项目代码规约（命名、类型注解、docstring）
- 所有金额字段用 Decimal(18,2)
- 错误用 AuditSystemError 继承的自定义异常，带错误码
- [其他特定约束]
```

#### 2.4.2 AI 协作禁忌

**永远不要让 AI**：
*   无上下文地"写一个类似功能的代码" → 会出现风格漂移
*   修改数据模型 → 必须自己决策后给 AI 明确指令
*   设计业务流 → AI 不知道你的业务优先级
*   写 Prompt Injection 风险代码（如 `os.system(user_input)`）
*   跳过类型注解或 docstring

**AI 写完代码后自己必须做**：
1.  通读一遍，检查命名 / 类型 / docstring 是否合规
2.  `black` 格式化
3.  `ruff check` 检查
4.  手工跑一下关键路径
5.  写一两个断言测试验证

### 2.5 Git 与版本管理

*   **主分支**：`main`
*   **开发分支**：每个阶段一个分支（`dev/stage-3-tb-parser`）
*   **Commit 信息**：中文即可，格式 `[模块] 动作描述`，如 `[tb] 完成表头扫描器` 
*   **Tag**：每完成一个阶段打 tag，如 `v0.3-stage-3-done`
*   **不 Commit**：`.env` / `media/` / `*.pyc` / `logs/` / 生成文件（加入 `.gitignore`）
---

## 三、 MVP 数据模型（完整抄录工程文档 §20，标注 MVP 使用字段）

本章所有模型代码可以**直接复制到 Django 项目中使用**。未标注为 MVP 使用的字段**保留在模型中但业务逻辑不用**（为未来升级留接口）。

### 3.1 `BaseModel` 基类

```python
# core/models.py
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class BaseModel(models.Model):
    """所有业务模型的抽象基类。MVP 阶段 tenant_id 恒为 1，version 不做乐观锁校验。"""
    tenant_id = models.BigIntegerField(default=1, db_index=True)  # MVP 恒为 1
    version = models.PositiveIntegerField(default=0)              # MVP 不做校验
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)  # MVP 使用
    updated_at = models.DateTimeField(auto_now=True)                     # MVP 使用
    created_by = models.ForeignKey(                                      # MVP 使用
        User, on_delete=models.PROTECT,
        related_name="+", null=True, editable=False
    )
    updated_by = models.ForeignKey(                                      # MVP 使用
        User, on_delete=models.PROTECT,
        related_name="+", null=True, editable=False
    )

    class Meta:
        abstract = True
```

### 3.2 `Client` 客户主表

```python
# clients/models.py
from django.db import models
from core.models import BaseModel


class Client(BaseModel):
    IDENTIFIER_TYPE_CHOICES = [
        ('USCC', '统一社会信用代码'),
        ('ORG_CODE', '组织机构代码'),
        ('OVERSEAS', '境外企业编号'),
        ('OTHER', '其他'),
    ]

    # MVP 使用
    identifier_type = models.CharField(max_length=16, choices=IDENTIFIER_TYPE_CHOICES, default='USCC')
    identifier = models.CharField(max_length=64, db_index=True)
    legal_name = models.CharField(max_length=255, db_index=True)
    
    # MVP 保留但不用
    legacy_identifier = models.CharField(max_length=64, blank=True, default='')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'identifier_type', 'identifier'],
                name='uq_client_identifier'
            )
        ]

    def __str__(self) -> str:
        return f"{self.legal_name} ({self.identifier})"
```

### 3.3 `PersonPool` 人员花名册

```python
# persons/models.py
from django.db import models
from core.models import BaseModel


class PersonPool(BaseModel):
    """全所人员花名册。MVP 阶段助理不做登录，只是项目组成员名录。"""
    # MVP 使用
    employee_id = models.CharField(max_length=32, db_index=True)
    name = models.CharField(max_length=64)
    phone = models.CharField(max_length=20, blank=True, default='')
    email = models.EmailField(blank=True, default='')
    is_pm = models.BooleanField(default=False, help_text="是否为项目经理")
    is_active = models.BooleanField(default=True)
    
    # MVP 不用但保留
    is_partner = models.BooleanField(default=False)
    is_eqr = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'employee_id'],
                name='uq_person_employee_id'
            )
        ]
```

### 3.4 `Engagement` 审计项目

```python
# engagements/models.py
from django.db import models
from core.models import BaseModel
from clients.models import Client
from persons.models import PersonPool


class Engagement(BaseModel):
    PERIOD_TYPE_CHOICES = [
        ('ANNUAL', '年度审计'),
        ('SEMIANNUAL', '半年度审阅'),
        ('QUARTERLY', '季度审阅'),
        ('MONTHLY', '月度审阅'),
        ('SPECIAL', '特殊期间'),
    ]
    ACCOUNTING_STANDARD_CHOICES = [
        ('CAS', '企业会计准则'),
        ('SME', '小企业会计准则'),  # MVP 保留枚举，但不灌 49 项数据
    ]
    PROJECT_NATURE_CHOICES = [
        ('AUDIT', '审计'),
        ('REVIEW', '审阅'),
        ('SPECIAL_ATTESTATION', '专项鉴证'),
        ('NET_ASSET_ATTESTATION', '净资产鉴证'),
        ('OTHER', '其他'),
    ]
    ARCHIVAL_STATUS_CHOICES = [
        ('DRAFT', '在途'),
        ('REVIEW', '复核中'),
        ('ARCHIVED', '已归档'),
    ]

    # MVP 使用
    client = models.ForeignKey(Client, on_delete=models.PROTECT, related_name='engagements')
    snapshot_legal_name = models.CharField(max_length=255, editable=False)
    accounting_year = models.IntegerField(db_index=True)
    period_type = models.CharField(max_length=16, choices=PERIOD_TYPE_CHOICES, default='ANNUAL')
    period_start = models.DateField()
    period_end = models.DateField()
    accounting_standard = models.CharField(max_length=16, choices=ACCOUNTING_STANDARD_CHOICES, default='CAS')
    project_nature = models.CharField(max_length=32, choices=PROJECT_NATURE_CHOICES, default='AUDIT')
    engagement_no = models.CharField(max_length=32, unique=True, db_index=True)
    engagement_name = models.CharField(max_length=512)
    project_manager = models.ForeignKey(PersonPool, on_delete=models.PROTECT, related_name='managed_engagements')
    prior_engagement = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='subsequent_engagements'
    )
    
    # MVP 保留但业务不用
    project_partner = models.ForeignKey(
        PersonPool, on_delete=models.PROTECT, related_name='partnered_engagements',
        null=True, blank=True
    )
    senior_manager = models.ForeignKey(
        PersonPool, on_delete=models.PROTECT, related_name='senior_managed_engagements',
        null=True, blank=True
    )
    eqr_partner = models.ForeignKey(
        PersonPool, on_delete=models.PROTECT, related_name='eqr_engagements',
        null=True, blank=True
    )
    assistants = models.ManyToManyField(PersonPool, related_name='assisted_engagements', blank=True)
    archival_status = models.CharField(max_length=16, choices=ARCHIVAL_STATUS_CHOICES, default='DRAFT')
    archived_at = models.DateTimeField(null=True, blank=True)
    functional_currency = models.CharField(max_length=3, default='CNY')
    translation_rate_source = models.CharField(max_length=64, blank=True, default='')
    project_marker = models.CharField(max_length=16, default='OFFICIAL')
    risk_tier = models.CharField(max_length=16, default='STANDARD')

    class Meta:
        indexes = [
            models.Index(fields=['tenant_id', 'accounting_year']),
            models.Index(fields=['tenant_id', 'client', 'accounting_year']),
        ]

    def __str__(self) -> str:
        return self.engagement_no
```

### 3.5 `EngagementCard` 卡片通用表（MVP 优化设计）

**重要设计决策：** 工程文档中 6 张卡片字段分散存储。MVP 阶段为简化开发，改为**统一的卡片表**，字段存 JSON。这样做的理由：

1.  卡片字段 MVP 阶段不需要被独立查询/筛选（不进入搜索场景）
2.  Excel 导入导出时可以用统一的 JSON 处理逻辑
3.  跨项目克隆时可以直接复制 JSON 字段
4.  后续升级时可以从 JSON 提取字段为独立列（迁移有章法）

```python
# engagements/models.py
class EngagementCard(BaseModel):
    """6 张卡片的统一存储。每张卡片一条记录。"""
    CARD_TYPE_CHOICES = [
        ('CARD1_OVERVIEW', '卡片一：项目概况与风险定性'),
        ('CARD2_TEAM', '卡片二：项目组、时间与独立性'),
        ('CARD3_AGREEMENT', '卡片三：业务约定与特殊考虑'),
        ('CARD4_PROFILE', '卡片四：企业画像与工商快照'),
        # 卡片五用独立的 RelatedPartyEntry 表，不走 JSON（因为是明细列表）
        ('CARD6_MATERIALITY', '卡片六：重要性水平设定'),
    ]
    
    engagement = models.ForeignKey(Engagement, on_delete=models.CASCADE, related_name='cards')
    card_type = models.CharField(max_length=32, choices=CARD_TYPE_CHOICES)
    content = models.JSONField(default=dict, blank=True)
    is_completed = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['engagement', 'card_type'],
                name='uq_engagement_card_type'
            )
        ]
```

**每张卡片的 content JSON 结构**（见第五章"每张卡片字段清单"）。

### 3.6 `RelatedPartyEntry` 关联方条目（卡片五专用）

```python
# engagements/models.py
class RelatedPartyEntry(BaseModel):
    RELATIONSHIP_CHOICES = [
        ('ULTIMATE_CONTROLLER', '最终控制方'),
        ('PARENT', '母公司'),
        ('SUBSIDIARY', '子公司'),
        ('SIBLING', '兄弟公司'),
        ('ASSOCIATE', '联营/合营'),
        ('KEY_MANAGEMENT', '关键管理人员'),
        ('OTHER_RELATED', '其他关联方'),
    ]

    engagement = models.ForeignKey(Engagement, on_delete=models.CASCADE, related_name='related_parties')
    party_legal_name = models.CharField(max_length=255)
    party_identifier = models.CharField(max_length=64, blank=True, default='')
    relationship_type = models.CharField(max_length=32, choices=RELATIONSHIP_CHOICES)
    shareholding_ratio = models.DecimalField(max_digits=5, decimal_places=4, null=True, blank=True)
    period_transaction_amount = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True)
    notes = models.TextField(blank=True, default='')

    class Meta:
        indexes = [
            models.Index(fields=['engagement', 'relationship_type']),
        ]
```

### 3.7 `MaterialityConfig` 重要性水平（卡片六专用）

```python
# engagements/models.py
class MaterialityConfig(BaseModel):
    BENCHMARK_CHOICES = [
        ('NET_ASSET', '净资产'),
        ('REVENUE', '营业收入'),
        ('PROFIT_TOTAL', '利润总额'),
        ('PROFIT_BEFORE_TAX', '税前利润'),
        ('TOTAL_ASSET', '资产总额'),
        ('OTHER', '其他'),
    ]

    engagement = models.OneToOneField(Engagement, on_delete=models.CASCADE, related_name='materiality')
    benchmark_type = models.CharField(max_length=32, choices=BENCHMARK_CHOICES)
    benchmark_value = models.DecimalField(max_digits=18, decimal_places=2)
    percentage = models.DecimalField(max_digits=5, decimal_places=4, help_text="如 0.01 表示 1%")
    overall_materiality = models.DecimalField(max_digits=18, decimal_places=2)
    performance_materiality_ratio = models.DecimalField(max_digits=5, decimal_places=4, default=0.75)
    performance_materiality = models.DecimalField(max_digits=18, decimal_places=2)
    clearly_trivial_threshold = models.DecimalField(max_digits=18, decimal_places=2)
    justification = models.TextField()
```

### 3.8 `ImportBatch` 和 `TBLine` 导入批次与明细

```python
# tb/models.py
from django.db import models
from core.models import BaseModel
from engagements.models import Engagement


class ImportBatch(BaseModel):
    STATUS_CHOICES = [
        ('PARSING', '解析中'),
        ('READY_FOR_REVIEW', '待审核'),
        ('SAVED', '已入库'),
        ('SUPERSEDED', '已被覆盖'),
    ]

    engagement = models.ForeignKey(Engagement, on_delete=models.CASCADE, related_name='import_batches')
    original_filename = models.CharField(max_length=255)
    file_path = models.CharField(max_length=512)  # MEDIA_ROOT 相对路径
    file_hash = models.CharField(max_length=64)
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='PARSING')
    source_software = models.CharField(max_length=32, blank=True, default='')
    parsing_result = models.JSONField(default=dict, blank=True, help_text="解析诊断信息")
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['engagement'],
                condition=models.Q(is_active=True),
                name='uq_engagement_active_batch'
            )
        ]
```

```python
# tb/models.py
from standards.models import StandardLine


class TBLine(BaseModel):
    MAPPING_SOURCE_CHOICES = [
        ('HIST', '历史记忆'),
        ('KEYWORD', '关键词'),
        ('PREFIX', '编码前缀'),
        ('MANUAL', '人工'),
    ]
    MAPPING_COLOR_CHOICES = [
        ('BLUE', '蓝色'),
        ('GREEN', '绿色'),
        ('YELLOW', '黄色'),
        ('ORANGE', '橙色'),
    ]

    import_batch = models.ForeignKey(ImportBatch, on_delete=models.CASCADE, related_name='tb_lines')
    client_account_code = models.CharField(max_length=64, db_index=True)
    client_account_name = models.CharField(max_length=255)
    account_level = models.PositiveSmallIntegerField()
    parent = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True, related_name='children'
    )
    opening_balance = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    period_debit = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    period_credit = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    closing_balance = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    standard_line = models.ForeignKey(
        StandardLine, on_delete=models.PROTECT, null=True, blank=True, related_name='mapped_tb_lines'
    )
    mapping_source = models.CharField(max_length=16, choices=MAPPING_SOURCE_CHOICES, blank=True, default='')
    mapping_color = models.CharField(max_length=8, choices=MAPPING_COLOR_CHOICES, blank=True, default='')

    class Meta:
        indexes = [
            models.Index(fields=['import_batch', 'client_account_code']),
        ]
```

### 3.9 `StandardLine` 标准底稿科目

```python
# standards/models.py
from django.db import models


class StandardLine(models.Model):
    ACCOUNTING_STANDARD_CHOICES = [
        ('CAS', 'CAS 企业会计准则'),
        ('SME', 'SME 小企业会计准则'),
    ]
    CATEGORY_CHOICES = [
        ('ASSET', '资产'),
        ('LIABILITY', '负债'),
        ('EQUITY', '所有者权益'),
        ('INCOME', '损益'),
        ('OCI', '其他综合收益'),
    ]

    accounting_standard = models.CharField(max_length=16, choices=ACCOUNTING_STANDARD_CHOICES, db_index=True)
    code = models.CharField(max_length=32, db_index=True)
    name = models.CharField(max_length=128)
    name_en = models.CharField(max_length=128, blank=True, default='')  # MVP 不填
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = [('accounting_standard', 'code')]
        ordering = ['display_order']

    def __str__(self) -> str:
        return f"[{self.code}] {self.name}"
```

### 3.10 `AccountMapping` 映射记忆

```python
# mapping/models.py
from django.db import models
from core.models import BaseModel
from clients.models import Client
from standards.models import StandardLine


class AccountMapping(BaseModel):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='mappings')
    accounting_standard = models.CharField(max_length=16, choices=StandardLine.ACCOUNTING_STANDARD_CHOICES)
    client_account_code = models.CharField(max_length=64)
    last_client_account_name = models.CharField(max_length=255)
    standard_line = models.ForeignKey(StandardLine, on_delete=models.PROTECT)
    mapping_source = models.CharField(max_length=16, default='MANUAL')
    confidence_score = models.PositiveSmallIntegerField(default=100)
    last_used_at = models.DateTimeField(auto_now=True)
    
    # MVP 预留不用
    split_ratio = models.JSONField(default=dict, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['tenant_id', 'client', 'accounting_standard', 'client_account_code'],
                name='uq_account_mapping'
            )
        ]
```

### 3.11 `VoucherLine` 凭证流水

```python
# vouchers/models.py
from django.db import models
from core.models import BaseModel
from engagements.models import Engagement
from tb.models import TBLine


class VoucherUploadBatch(BaseModel):
    """明细账上传批次。一个项目可以有多个（按科目拆分上传场景）。"""
    engagement = models.ForeignKey(Engagement, on_delete=models.CASCADE, related_name='voucher_batches')
    original_filename = models.CharField(max_length=255)
    file_path = models.CharField(max_length=512)
    scope_description = models.CharField(
        max_length=255, blank=True, default='',
        help_text="本批涵盖的科目描述，如'1001 现金、1002 银行存款'"
    )
    row_count = models.PositiveIntegerField(default=0)
    

class VoucherLine(BaseModel):
    """凭证明细行（最细粒度）。用于底稿填充的数据源。"""
    engagement = models.ForeignKey(Engagement, on_delete=models.CASCADE, related_name='voucher_lines')
    upload_batch = models.ForeignKey(VoucherUploadBatch, on_delete=models.CASCADE, related_name='lines')
    voucher_date = models.DateField()
    voucher_no = models.CharField(max_length=64)
    summary = models.TextField(blank=True, default='')  # 摘要
    account_code = models.CharField(max_length=64, db_index=True)
    account_path = models.CharField(max_length=512, help_text="科目全路径，如 '1221.01.客户A'")
    debit_amount = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    credit_amount = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    balance = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    counterparty = models.CharField(max_length=255, blank=True, default='', db_index=True)
    
    # MVP 预留（外币等）
    original_currency = models.CharField(max_length=3, blank=True, default='')
    original_amount = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=['engagement', 'account_code']),
            models.Index(fields=['engagement', 'voucher_date']),
            models.Index(fields=['engagement', 'counterparty']),
        ]
```

### 3.12 `WorkingPaperTemplate` 与 `TemplateSlot` 底稿模板

```python
# templates_wp/models.py
from django.db import models
from core.models import BaseModel


class WorkingPaperTemplate(BaseModel):
    PHASE_CHOICES = [
        ('PLANNING', '计划阶段'),
        ('EXECUTION', '执行阶段'),
        ('COMPLETION', '完成阶段'),
    ]

    index_code = models.CharField(max_length=32, db_index=True, help_text="如 A1 / B1 / D")
    name = models.CharField(max_length=128)
    phase = models.CharField(max_length=16, choices=PHASE_CHOICES, default='EXECUTION')
    accounting_standard = models.CharField(max_length=16, default='CAS')
    standard_line = models.ForeignKey(
        'standards.StandardLine', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='wp_templates',
        help_text="该底稿主要关联的标准报表项目（如 A1 对应货币资金）"
    )
    template_file = models.FileField(upload_to='template_uploads/')
    detected_slots = models.JSONField(default=list, blank=True, help_text="解析出的槽位列表")
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = [('tenant_id', 'index_code', 'accounting_standard')]


class GeneratedWorkingPaper(BaseModel):
    """生成的底稿实例（一个项目 × 一个模板 = 一份生成的底稿）。"""
    STATUS_CHOICES = [
        ('GENERATED', '已生成，待分发'),
        ('DISTRIBUTED', '已分发（PM 线下分发，此处仅标记）'),
        ('RETURNED', '已回传'),
        ('ACCEPTED', '已接收'),
    ]

    engagement = models.ForeignKey('engagements.Engagement', on_delete=models.CASCADE, related_name='working_papers')
    template = models.ForeignKey(WorkingPaperTemplate, on_delete=models.PROTECT)
    generated_file = models.FileField(upload_to='generated_wp/')
    filled_slots = models.JSONField(default=dict, blank=True, help_text="填充时的槽位值快照")
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='GENERATED')
    
    # 回传相关
    returned_file = models.FileField(upload_to='wp_uploads_returned/', null=True, blank=True)
    returned_at = models.DateTimeField(null=True, blank=True)
    returned_by_name = models.CharField(max_length=64, blank=True, default='', help_text="助理姓名，自由填写")
```

### 3.13 `ReportTemplate` 报告模板

```python
# templates_rpt/models.py
from django.db import models
from core.models import BaseModel


class ReportTemplate(BaseModel):
    name = models.CharField(max_length=128)
    accounting_standard = models.CharField(max_length=16, default='CAS')
    template_file = models.FileField(upload_to='template_uploads/')
    detected_slots = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)


class GeneratedReport(BaseModel):
    engagement = models.ForeignKey('engagements.Engagement', on_delete=models.CASCADE, related_name='reports')
    template = models.ForeignKey(ReportTemplate, on_delete=models.PROTECT)
    generated_file = models.FileField(upload_to='generated_rpt/')
    filled_slots = models.JSONField(default=dict, blank=True)
```

### 3.14 `AdjustmentEntry` 调整分录

```python
# adjustments/models.py
from django.db import models
from core.models import BaseModel
from engagements.models import Engagement
from tb.models import TBLine
from standards.models import StandardLine


class AdjustmentEntry(BaseModel):
    ENTRY_TYPE_CHOICES = [
        ('AJE', '审计调整'),
        ('RJE', '重分类'),
    ]
    STATUS_CHOICES = [
        ('DRAFT', '草稿'),
        ('EFFECTIVE', '生效'),
        ('VOIDED', '作废'),
    ]
    SOURCE_CHOICES = [
        ('MANUAL', '人工录入'),
        ('EXTRACTED', '从底稿提取'),
    ]

    engagement = models.ForeignKey(Engagement, on_delete=models.CASCADE, related_name='adjustments')
    entry_type = models.CharField(max_length=8, choices=ENTRY_TYPE_CHOICES)
    sequence_no = models.PositiveIntegerField()
    description = models.TextField()
    
    # AJE 借贷方指向 TBLine
    debit_tbline = models.ForeignKey(
        TBLine, on_delete=models.PROTECT, null=True, blank=True, related_name='debit_ajes'
    )
    credit_tbline = models.ForeignKey(
        TBLine, on_delete=models.PROTECT, null=True, blank=True, related_name='credit_ajes'
    )
    # RJE 借贷方指向 StandardLine
    debit_standard = models.ForeignKey(
        StandardLine, on_delete=models.PROTECT, null=True, blank=True, related_name='debit_rjes'
    )
    credit_standard = models.ForeignKey(
        StandardLine, on_delete=models.PROTECT, null=True, blank=True, related_name='credit_rjes'
    )
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='DRAFT')
    source = models.CharField(max_length=16, choices=SOURCE_CHOICES, default='MANUAL')
    
    # 来源关联
    extracted_from = models.ForeignKey(
        'templates_wp.GeneratedWorkingPaper', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='extracted_ajes'
    )
    
    # MVP 预留
    adjustment_nature = models.CharField(max_length=32, default='CURRENT_PERIOD')
    rolled_from = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True, related_name='rolled_to'
    )

    class Meta:
        unique_together = [('engagement', 'sequence_no')]
```

### 3.15 数据模型初始化流程

安装好 Django 后：

```bash
# 1. 创建迁移
python manage.py makemigrations

# 2. 执行迁移
python manage.py migrate

# 3. 创建超级用户
python manage.py createsuperuser

# 4. 灌入 91 项 CAS 标准科目
python manage.py loaddata standards/fixtures/cas_91_lines.json

# 5. 灌入演示种子数据（可选，做完主流程再做）
python manage.py seed_demo_clients
python manage.py seed_demo_engagement
```

---

## 四、 每张卡片的字段清单（JSON 结构定义）

本章定义 6 张卡片的 `content` JSON 字段结构。**这个结构就是 Excel 导入导出模板的结构**。

### 4.1 卡片一：项目概况与风险定性

**Excel Sheet 名称：** `01_项目概况`  
**结构：** 横表，1 行  
**JSON Key 对应：**

| 字段 Key | 类型 | Excel 列名 | 必填 | 备注 |
|---|---|---|---|---|
| `audit_type` | enum | 审计类型 | 是 | `CONTINUOUS`（连续审计）/ `INITIAL`（首次审计） |
| `internal_control_reliability` | enum | 内部控制信赖度 | 是 | `HIGH` / `MEDIUM` / `LOW` |
| `risk_overall` | enum | 整体风险评估 | 是 | `HIGH` / `MEDIUM` / `LOW` |
| `engagement_notes` | text | 项目备注 | 否 | 多行文字 |

### 4.2 卡片二：项目组、时间与独立性

**Excel Sheet 名称：** `02_项目组`  
**结构：** 横表，1 行（主表） + 助理列表副表（多行）  
**主表字段：**

| 字段 Key | 类型 | Excel 列名 | 必填 | 备注 |
|---|---|---|---|---|
| `planned_start_date` | date | 计划进场日 | 是 | YYYY-MM-DD |
| `planned_report_date` | date | 计划出具报告日 | 是 | YYYY-MM-DD |
| `independence_declared` | bool | 独立性声明已签署 | 是 | 是 / 否 |
| `independence_signed_date` | date | 独立性签署日 | 否 | - |
| `team_notes` | text | 项目组备注 | 否 | - |

**副表（助理列表）Excel Sheet 名称：** `02b_审计助理`  
**结构：** 明细表，N 行

| 字段 Key | 类型 | Excel 列名 | 必填 | 备注 |
|---|---|---|---|---|
| `assistant_employee_id` | str | 员工 ID | 是 | 与 PersonPool 匹配 |
| `assistant_name` | str | 姓名 | 是 | - |
| `role_description` | str | 角色描述 | 否 | 如"负责 A1/B1"、"负责凭证抽查" |

### 4.3 卡片三：业务约定与特殊考虑

**Excel Sheet 名称：** `03_业务约定`  
**结构：** 横表，1 行

| 字段 Key | 类型 | Excel 列名 | 必填 | 备注 |
|---|---|---|---|---|
| `report_purpose` | text | 报告目的 | 是 | 多行 |
| `fee_amount` | decimal(18,2) | 审计收费（元） | 否 | - |
| `fee_notes` | text | 收费备注 | 否 | - |
| `predecessor_auditor_status` | enum | 前任审计师情况 | 是 | `NONE` / `LETTER_SENT` / `LETTER_DECLINED` |
| `predecessor_auditor_name` | str | 前任审计师事务所 | 否 | - |
| `using_other_auditors` | bool | 利用其他审计师工作 | 是 | 是 / 否 |
| `other_auditors_description` | text | 其他审计师情况说明 | 否 | - |

### 4.4 卡片四：企业画像与工商快照

**Excel Sheet 名称：** `04_企业画像`  
**结构：** 横表，1 行

| 字段 Key | 类型 | Excel 列名 | 必填 | 备注 |
|---|---|---|---|---|
| `legal_representative` | str | 法定代表人 | 否 | - |
| `cfo_name` | str | 财务负责人 | 否 | - |
| `cfo_phone` | str | 财务负责人电话 | 否 | - |
| `cfo_email` | str | 财务负责人邮箱 | 否 | - |
| `registered_capital` | decimal(18,2) | 注册资本（万元） | 否 | - |
| `paid_in_capital` | decimal(18,2) | 实收资本（万元） | 否 | - |
| `business_scope` | text | 主营业务范围 | 否 | 多行长文本 |
| `recipient_name` | str | 报告收件人 | 否 | - |
| `recipient_address` | text | 报告寄送地址 | 否 | - |

### 4.5 卡片五：集团架构与关联方（独立表 RelatedPartyEntry）

**Excel Sheet 名称：** `05_关联方`  
**结构：** 明细表，N 行

| 字段 Key | 类型 | Excel 列名 | 必填 | 备注 |
|---|---|---|---|---|
| `party_legal_name` | str | 关联方法定全称 | 是 | - |
| `party_identifier` | str | 关联方标识编号 | 否 | USCC 等 |
| `relationship_type` | enum | 关系类型 | 是 | `ULTIMATE_CONTROLLER` / `PARENT` / `SUBSIDIARY` / `SIBLING` / `ASSOCIATE` / `KEY_MANAGEMENT` / `OTHER_RELATED` |
| `shareholding_ratio` | decimal(5,4) | 持股比例 | 否 | 0-1 之间，如 0.6 表示 60% |
| `period_transaction_amount` | decimal(18,2) | 本期交易金额（元） | 否 | - |
| `notes` | text | 备注 | 否 | - |

### 4.6 卡片六：重要性水平（独立表 MaterialityConfig）

**Excel Sheet 名称：** `06_重要性水平`  
**结构：** 横表，1 行

| 字段 Key | 类型 | Excel 列名 | 必填 | 备注 |
|---|---|---|---|---|
| `benchmark_type` | enum | 基准类型 | 是 | `NET_ASSET` / `REVENUE` / `PROFIT_TOTAL` / `PROFIT_BEFORE_TAX` / `TOTAL_ASSET` / `OTHER` |
| `benchmark_value` | decimal(18,2) | 基准金额（元） | 是 | - |
| `percentage` | decimal(5,4) | 百分比 | 是 | 0-1 之间，如 0.01 表示 1% |
| `performance_materiality_ratio` | decimal(5,4) | 执行重要性比例 | 是 | 通常 0.5-0.75 |
| `clearly_trivial_threshold_ratio` | decimal(5,4) | 微小错报阈值比例 | 否 | 默认 0.05（总体重要性的 5%） |
| `justification` | text | 选择基准的理由 | 是 | 多行 |

**自动计算字段**（导入时由系统计算，不需在 Excel 中填写）：
*   `overall_materiality` = `benchmark_value * percentage`
*   `performance_materiality` = `overall_materiality * performance_materiality_ratio`
*   `clearly_trivial_threshold` = `overall_materiality * clearly_trivial_threshold_ratio`

---

## 五、 按阶段开发路线图

本章是 MVP 清单的**主体**。**严格按阶段推进**，每个阶段结束时都要能跑通一个"可演示的切片"。

每个阶段的结构：
*   **目标**：本阶段要达到什么状态
*   **可演示切片**：阶段结束时能给别人看什么
*   **前置依赖**：开始前必须完成的工作
*   **任务列表**：具体要做什么（带依赖顺序）
*   **验收标准**：满足什么条件才算完成
*   **关键决策点**：需要你做的决策
*   **风险提示**：常见坑

---

### 阶段 0：基础设施搭建

#### 目标
建立一个能跑起来的 Django 骨架，包含所有基础设施（数据库、前端、日志、错误处理）。**不包含任何业务逻辑**。

#### 可演示切片
访问 `http://localhost:8000`，看到一个"你好，AI Audit"的页面。访问 `/admin`，能用超级用户登录 Django Admin。

#### 前置依赖
*   Python 3.11+ 已安装
*   Git 已配置

#### 任务列表

**0.1 项目初始化**

创建项目目录，建立虚拟环境：

```bash
mkdir ai_audit && cd ai_audit
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装核心依赖（锁定版本）
pip install django==5.0
pip install pandas
pip install openpyxl
pip install xlrd==1.2.0     # 严格锁定
pip install docxtpl
pip install python-docx
pip install django-htmx
pip install python-decouple  # 环境变量管理

pip freeze > requirements.txt

# 创建 Django 项目
django-admin startproject ai_audit .
```

**0.2 基础配置**

编辑 `ai_audit/settings.py`：

```python
# settings.py 关键配置（其他保持默认）
from pathlib import Path
from decouple import config

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = config('SECRET_KEY', default='dev-key-change-in-prod')
DEBUG = config('DEBUG', default=True, cast=bool)
ALLOWED_HOSTS = ['*'] if DEBUG else []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_htmx',
    
    # 业务 app（随阶段推进逐步添加）
    'core',
    'clients',
    'persons',
    'engagements',
    'standards',
    'mapping',
    'tb',
    'vouchers',
    'templates_wp',
    'templates_rpt',
    'adjustments',
    'excel_io',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django_htmx.middleware.HtmxMiddleware',
    
    'core.middleware.ErrorCodeMiddleware',  # 自己写
]

# 时区
USE_TZ = True
TIME_ZONE = 'Asia/Shanghai'
LANGUAGE_CODE = 'zh-hans'

# 数据库
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 静态资源
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# 媒体文件
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# 日志配置
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '[{asctime}] [{levelname}] [{name}] {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'filename': BASE_DIR / 'logs' / 'ai_audit.log',
            'when': 'midnight',
            'backupCount': 30,
            'formatter': 'verbose',
        },
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
}

# MVP 配置
MVP_CONFIG = {
    'MAX_HEADER_SCAN_ROWS': 30,
    'LEVENSHTEIN_THRESHOLD': 0.3,
    'TEMPLATE_SLOT_PATTERN': r'\{\{([^}]+)\}\}',
}
```

**0.3 目录结构创建**

按第 2.2 节的目录结构，一次性创建所有空 app 骨架：

```bash
# 创建各个业务 app
python manage.py startapp core
python manage.py startapp clients
python manage.py startapp persons
python manage.py startapp engagements
python manage.py startapp standards
python manage.py startapp mapping
python manage.py startapp tb
python manage.py startapp vouchers
python manage.py startapp templates_wp
python manage.py startapp templates_rpt
python manage.py startapp adjustments
python manage.py startapp excel_io

# 创建子目录
for app in clients persons engagements tb vouchers templates_wp templates_rpt adjustments; do
  mkdir -p $app/services
  touch $app/services/__init__.py
done

mkdir -p tb/parsers && touch tb/parsers/__init__.py
mkdir -p vouchers/parsers && touch vouchers/parsers/__init__.py
mkdir -p engagements/cards && touch engagements/cards/__init__.py

# 创建模板和静态目录
mkdir -p templates/partials static/src static/dist static/vendor media logs
mkdir -p dicts seeds tests/integration tests/fixtures
```

**0.4 核心模块实现**

在 `core/` 中实现基础组件：

*   `core/models.py`：`BaseModel` 基类（见第 3.1 节）
*   `core/exceptions.py`：异常体系（见下文）
*   `core/middleware.py`：错误处理中间件
*   `core/utils.py`：工具函数

`core/exceptions.py`：

```python
class AuditSystemError(Exception):
    """所有业务异常的基类。"""
    error_code: str = 'MVP-SYSTEM-000'
    user_message: str = '系统错误'

    def __init__(self, message: str = '', detail: dict | None = None):
        self.detail = detail or {}
        super().__init__(message or self.user_message)

    def to_dict(self) -> dict:
        return {
            'error_code': self.error_code,
            'message': self.user_message,
            'detail': self.detail,
            'traceback': str(self),
        }


# 具体错误码按模块定义
class ClientIdentifierDuplicateError(AuditSystemError):
    error_code = 'MVP-CLIENT-001'
    user_message = '客户标识已存在'


class HeaderNotFoundError(AuditSystemError):
    error_code = 'MVP-TB-001'
    user_message = '无法在前 30 行定位到 TB 表头'


class MappingAmbiguousError(AuditSystemError):
    error_code = 'MVP-MAP-001'
    user_message = '映射存在歧义'


class SlotNotFoundError(AuditSystemError):
    error_code = 'MVP-WP-001'
    user_message = '模板槽位未找到'

# ...（其他具体错误码按模块逐步添加）
```

`core/middleware.py`：

```python
import logging
from django.http import JsonResponse, HttpResponse
from django.template.response import TemplateResponse
from .exceptions import AuditSystemError

logger = logging.getLogger(__name__)


class ErrorCodeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_exception(self, request, exception):
        if isinstance(exception, AuditSystemError):
            logger.warning(f"业务异常 {exception.error_code}: {exception}")
            # HTMX 请求返回片段
            if request.htmx:
                return TemplateResponse(
                    request, 'partials/_error.html',
                    {'error': exception.to_dict()}, status=400
                )
            # 普通请求
            return JsonResponse(exception.to_dict(), status=400)
        return None
```

**0.5 前端基础资源**

*   下载 HTMX 与 Alpine.js 到 `static/vendor/`：
    *   `htmx.min.js`（从 https://htmx.org/ 下载 2.x 版本）
    *   `alpine.min.js`（从 https://alpinejs.dev/ 下载 3.x 版本）
*   配置 Tailwind（本地构建流）：
    ```bash
    # 安装 Tailwind CLI
    npm init -y
    npm install -D tailwindcss
    npx tailwindcss init
    ```
    
    编辑 `tailwind.config.js`：
    ```javascript
    module.exports = {
      content: ['./templates/**/*.html'],
      theme: { extend: {} },
      plugins: [],
    }
    ```
    
    创建 `static/src/input.css`：
    ```css
    @tailwind base;
    @tailwind components;
    @tailwind utilities;
    ```
    
    构建命令：
    ```bash
    npx tailwindcss -i ./static/src/input.css -o ./static/dist/output.css --watch
    ```

**0.6 Base 模板**

创建 `templates/base.html`：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}AI Audit{% endblock %}</title>
    <link rel="stylesheet" href="{% static 'dist/output.css' %}">
    <script defer src="{% static 'vendor/alpine.min.js' %}"></script>
    <script src="{% static 'vendor/htmx.min.js' %}"></script>
</head>
<body class="bg-gray-50 min-h-screen">
    {% include 'partials/_nav.html' %}
    
    <main class="container mx-auto px-4 py-8">
        {% block content %}{% endblock %}
    </main>
    
    <div id="toast-container" class="fixed top-4 right-4 z-50"></div>
</body>
</html>
```

#### 验收标准
*   `python manage.py runserver` 能启动
*   访问 `/admin` 能用超级用户登录
*   访问 `/` 能看到 base.html 渲染的页面
*   手动抛一个 `ClientIdentifierDuplicateError` 测试中间件能捕获并返回错误码
*   `logs/ai_audit.log` 有写入
*   Tailwind 样式生效

#### 关键决策点
*   **决策**：SECRET_KEY 生成并保存在 `.env` 中，不进 Git
*   **决策**：Tailwind 构建模式选用 `--watch`（开发阶段方便）

#### 风险提示
*   **坑 1**：Django 5 的默认配置与 4.x 略有差异，`DEFAULT_AUTO_FIELD` 要显式设 `BigAutoField`
*   **坑 2**：`django-htmx` 要装 `pip install django-htmx` 并加到 `INSTALLED_APPS` 和 `MIDDLEWARE` 两处
*   **坑 3**：HTMX JS 文件版本，2.x 语法与 1.x 有变化，确保下载 2.x

#### 本阶段预估工作量
一个完整的工作日（约 6-8 小时专注时间）。

---

### 阶段 1：账号、客户、人员、项目

#### 目标
完成业务主线的"起点三样"：登录、客户档案、人员花名册、项目创建。**不包含卡片和 TB**。

#### 可演示切片
*   用超级用户登录
*   进入"客户档案"，通过网页手动新建 3 个客户
*   进入"人员花名册"，手动新建 5 个人员（其中 2 个标为 PM）
*   进入"项目列表"，新建 1 个项目（选客户 + 选 PM + 填基本字段）
*   项目列表展示新建的项目

#### 前置依赖
阶段 0 完成。

#### 任务列表

**1.1 数据模型迁移**

按第 3.2、3.3、3.4 节，编写：
*   `clients/models.py`：`Client`
*   `persons/models.py`：`PersonPool`
*   `engagements/models.py`：`Engagement`（**先只做主模型，EngagementCard 等下阶段再加**）

```bash
python manage.py makemigrations
python manage.py migrate
```

**1.2 Django Admin 配置**

在每个 app 的 `admin.py` 里简单注册（用于调试）：

```python
# clients/admin.py
from django.contrib import admin
from .models import Client

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['identifier', 'legal_name', 'identifier_type', 'created_at']
    search_fields = ['identifier', 'legal_name']
```

类似地注册 `PersonPool`、`Engagement`。

**1.3 客户模块 CRUD**

*   `clients/views.py`：
    *   `client_list_view`：列表页（支持搜索）
    *   `client_create_view`：新建（HTMX 弹窗表单）
    *   `client_detail_view`：详情页（可编辑）
    *   `client_delete_view`：软删除（MVP 阶段直接硬删也可以）
*   `clients/forms.py`：`ClientForm`（基于 ModelForm）
*   `clients/urls.py`：URL 配置，`app_name = 'clients'`
*   `templates/clients/`：
    *   `list.html`：列表页
    *   `_form.html`：表单片段（HTMX 加载）
    *   `_row.html`：表格行片段（增删改后返回这个）

**1.4 客户 Excel 批量导入**

*   创建 `excel_io/base.py`：`ExcelIOBase` 抽象基类
*   创建 `clients/services/client_io.py`：`ClientImporter` / `ClientExporter`
*   在客户列表页加"Excel 导入"按钮，走 HTMX 弹窗

`excel_io/base.py` 骨架：

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
import openpyxl
from io import BytesIO


@dataclass
class ImportResult:
    success_count: int = 0
    failed_count: int = 0
    failures: list[dict] = field(default_factory=list)  # [{'row': 2, 'reason': 'xxx'}]
    warnings: list[str] = field(default_factory=list)


@dataclass
class SheetSchema:
    """定义一个 Excel Sheet 的结构。"""
    sheet_name: str
    columns: list[dict]  # [{'key': 'identifier', 'label': '标识编号', 'required': True, 'type': 'str'}]
    row_mode: str = 'single'  # 'single' 或 'multiple'


class ExcelIOBase(ABC):
    """所有 Excel 导入导出的基类。"""

    @property
    @abstractmethod
    def schemas(self) -> list[SheetSchema]:
        """定义此对象的 Sheet 结构。"""

    @abstractmethod
    def import_from_excel(self, file_bytes: bytes, strategy: str = 'MERGE') -> ImportResult:
        """从 Excel 导入。strategy: MERGE / OVERWRITE"""

    @abstractmethod
    def export_to_excel(self) -> bytes:
        """导出为 Excel。"""

    @abstractmethod
    def generate_template(self) -> bytes:
        """生成空白模板供用户下载。"""
```

`clients/services/client_io.py` 实现：

```python
# 实现 ClientImporter 继承 ExcelIOBase
# schemas 返回 [SheetSchema('客户档案', [...])]
# import_from_excel 解析后调用 Client.objects.bulk_create 或 update_or_create
# export_to_excel 从 Client.objects.all() 生成 Excel
```

**1.5 人员模块 CRUD**

和客户模块对称，做 `persons/` 的：
*   列表、新建、编辑、删除视图
*   Excel 导入导出

**1.6 项目创建视图**

*   `engagements/views.py`：
    *   `engagement_list_view`：项目列表
    *   `engagement_create_view`：新建项目表单
    *   `engagement_detail_view`：项目详情（本阶段只显示基本信息，卡片和 TB 后续阶段再加）
*   `engagements/forms.py`：`EngagementForm`
    *   客户用**下拉搜索**（HTMX 联想），不用普通 select
    *   PM 用**下拉搜索**（仅显示 is_pm=True 的人员）
    *   期间起止日用 HTML5 date input
*   `templates/engagements/`：列表、表单、详情页
*   **关键：** 保存时自动：
    *   从客户复制当前 `legal_name` 到 `snapshot_legal_name`（永久锁定）
    *   按规则生成 `engagement_no`（如 `{accounting_year}{auto_seq}`）
    *   按规则生成 `engagement_name`（如 `2024-年度-北京某某公司-审计`）

**1.7 主菜单与导航**

更新 `templates/partials/_nav.html`：

```html
<nav class="bg-white border-b shadow-sm">
  <div class="container mx-auto px-4">
    <div class="flex justify-between items-center py-4">
      <a href="/" class="text-xl font-bold text-gray-800">AI Audit</a>
      <div class="flex gap-6">
        <a href="{% url 'clients:list' %}" class="text-gray-700 hover:text-blue-600">客户档案</a>
        <a href="{% url 'persons:list' %}" class="text-gray-700 hover:text-blue-600">人员花名册</a>
        <a href="{% url 'engagements:list' %}" class="text-gray-700 hover:text-blue-600">审计项目</a>
      </div>
      {% if user.is_authenticated %}
        <span class="text-gray-600">{{ user.username }} | <a href="{% url 'logout' %}">登出</a></span>
      {% endif %}
    </div>
  </div>
</nav>
```

#### 验收标准
*   能在客户列表新建、编辑、删除客户
*   能通过 Excel 批量导入客户
*   能下载空白模板，填好后上传导入
*   能通过 Excel 导出所有客户数据
*   人员模块同上
*   能创建项目，项目列表显示出来
*   项目的 `engagement_no` 和 `engagement_name` 自动生成正确
*   项目创建后 `snapshot_legal_name` 被正确锁定
*   客户删除或改名后，已有项目的 `snapshot_legal_name` 不变

#### 关键决策点
*   **engagement_no 的生成规则**：本 MVP 推荐 `{年份}{序号 4 位}` 格式，如 `20240001`
*   **Excel 导入失败策略**：单行失败不阻断，最后返回失败清单
*   **客户删除**：有关联项目的客户不允许删除（`on_delete=PROTECT`）

#### 风险提示
*   **坑 1**：Django ModelForm 的日期字段默认 widget 不是 `type="date"`，要显式指定 `widgets={'period_start': DateInput(attrs={'type': 'date'})}`
*   **坑 2**：`snapshot_legal_name` 用 `editable=False`，要在视图里赋值而不是通过表单
*   **坑 3**：Excel 导入时的日期列，pandas 读出来可能是 `Timestamp` 对象，需要 `.date()` 转换
*   **坑 4**：中文编码，CSV 不要用，强制 xlsx

#### 本阶段预估工作量
6-8 个工作日。

---

### 阶段 2：6 张卡片与 Excel 双向流转

#### 目标
实现 6 张卡片的在线填写和 Excel 导入导出。**这是 Demo 的"魔法时刻 ②"**。

#### 可演示切片
*   进入项目详情页，看到 6 张卡片的入口
*   点击某张卡片，弹出表单填写
*   填完后回到项目详情页，看到卡片标记为"已完成"
*   点击"下载卡片模板"，下载一个 Excel 文件，里面有 6 个 Sheet
*   在 Excel 里填好数据，上传
*   系统自动识别并填充所有卡片
*   点击"导出所有卡片"，下载包含当前填写内容的 Excel

#### 前置依赖
阶段 1 完成。

#### 任务列表

**2.1 数据模型扩展**

按第 3.5-3.7 节添加：
*   `engagements/models.py`：`EngagementCard`
*   `engagements/models.py`：`RelatedPartyEntry`
*   `engagements/models.py`：`MaterialityConfig`

```bash
python manage.py makemigrations
python manage.py migrate
```

**2.2 卡片的字段定义（Python 常量）**

在 `engagements/cards/schemas.py` 中定义 6 张卡片的字段结构（见第四章的字段清单）：

```python
# engagements/cards/schemas.py
from dataclasses import dataclass, field


@dataclass
class CardField:
    key: str
    label: str
    type: str  # str / text / bool / date / decimal / enum
    required: bool = False
    choices: list[tuple] = field(default_factory=list)  # [('HIGH', '高')] 
    help_text: str = ''


CARD1_SCHEMA = [
    CardField('audit_type', '审计类型', 'enum', required=True,
              choices=[('CONTINUOUS', '连续审计'), ('INITIAL', '首次审计')]),
    CardField('internal_control_reliability', '内部控制信赖度', 'enum', required=True,
              choices=[('HIGH', '高'), ('MEDIUM', '中'), ('LOW', '低')]),
    CardField('risk_overall', '整体风险评估', 'enum', required=True,
              choices=[('HIGH', '高'), ('MEDIUM', '中'), ('LOW', '低')]),
    CardField('engagement_notes', '项目备注', 'text', required=False),
]

# 类似地定义 CARD2_SCHEMA, CARD3_SCHEMA, CARD4_SCHEMA, CARD6_SCHEMA
# 卡片五用 RelatedPartyEntry 的字段（独立表）
```

**2.3 单卡片填写视图**

对每张卡片：
*   `engagements/views.py`：
    *   `card_edit_view(request, engagement_id, card_type)`：渲染表单
    *   `card_save_view(request, engagement_id, card_type)`：保存
*   `templates/engagements/_card_form.html`：通用表单片段（基于 schema 动态渲染）
    *   用 Alpine.js 做动态字段显示（如根据 benchmark_type 显示不同提示）
    *   HTMX 提交返回成功/失败片段

**2.4 卡片五独立处理（关联方列表）**

卡片五是 N 行明细，单独做：
*   `engagements/views.py`：`related_party_list_view` / `related_party_add_view` / `related_party_delete_view`
*   前端：表格展示 + 弹窗新增

**2.5 项目详情页面整合**

更新 `templates/engagements/detail.html`：

```html
{% extends 'base.html' %}
{% block content %}
<div>
  <h1>{{ engagement.engagement_name }}</h1>
  
  <section>
    <h2>风险评估卡片</h2>
    <div class="grid grid-cols-3 gap-4">
      {% for card_type, label in card_types %}
        <div class="border rounded p-4">
          <h3>{{ label }}</h3>
          {% if cards|card_completed:card_type %}
            <span class="badge-green">已完成</span>
          {% else %}
            <span class="badge-gray">未填写</span>
          {% endif %}
          <button hx-get="{% url 'engagements:card_edit' engagement.id card_type %}"
                  hx-target="#modal">编辑</button>
        </div>
      {% endfor %}
    </div>
    
    <div class="mt-4 flex gap-2">
      <a href="{% url 'engagements:cards_export' engagement.id %}" class="btn">导出 Excel</a>
      <a href="{% url 'engagements:cards_template' engagement.id %}" class="btn">下载模板</a>
      <button hx-get="{% url 'engagements:cards_import' engagement.id %}"
              hx-target="#modal" class="btn btn-primary">Excel 导入</button>
    </div>
  </section>
  
  <section class="mt-8">
    <h2>TB 数据</h2>
    <p>待阶段 3 实现</p>
  </section>
</div>

<div id="modal"></div>
{% endblock %}
```

**2.6 Excel 导入导出框架完善**

基于阶段 1 的 `excel_io/base.py`，完善：
*   `excel_io/importer.py`：通用导入器，支持多 Sheet
*   `excel_io/exporter.py`：通用导出器，生成 xlsx
*   `excel_io/merge_strategies.py`：合并策略（MERGE：空字段填、非空保留；OVERWRITE：全替换）

**2.7 卡片 Excel 导入导出实现**

创建 `engagements/services/card_io.py`：

```python
class EngagementCardsIO(ExcelIOBase):
    def __init__(self, engagement: Engagement):
        self.engagement = engagement

    @property
    def schemas(self) -> list[SheetSchema]:
        # 返回 6 个 Sheet 的 schema（+ 卡片二助理副表 + 卡片五关联方明细表）
        ...

    def import_from_excel(self, file_bytes: bytes, strategy='MERGE') -> ImportResult:
        # 1. 用 openpyxl 打开 workbook
        # 2. 遍历每个 Sheet，按 schema 解析
        # 3. 对应写入 EngagementCard / RelatedPartyEntry / MaterialityConfig
        # 4. 合并策略：MERGE 只填空字段；OVERWRITE 全覆盖
        ...

    def export_to_excel(self) -> bytes:
        # 1. 从 EngagementCard / RelatedPartyEntry / MaterialityConfig 读取
        # 2. 按 schema 生成 Excel（含 6 个 Sheet + 2 个副表）
        # 3. 空字段导出为空单元格
        ...

    def generate_template(self) -> bytes:
        # 生成空白模板（含表头、说明、示例数据）
        ...
```

**2.8 导入预览与合并策略**

导入时不直接写库，先显示预览页：

```
用户上传 Excel → 解析 → 显示预览
(卡片一: 3 字段将被填充，其中 2 个会覆盖现有值)
(卡片二: 5 字段将被填充，助理列表将新增 3 条)
(卡片五: 将新增 8 条关联方记录)
...
[选择合并策略: MERGE / OVERWRITE]
[确认导入] [取消]
```

#### 验收标准
*   6 张卡片都能单独填写保存
*   卡片五的关联方可以添加、删除
*   卡片六的重要性水平能自动计算（overall / performance / trivial）
*   下载空白模板，Excel 包含 6 个 Sheet + 助理副表 + 关联方副表
*   模板里有列说明和示例数据
*   按模板填好后上传，能正确写入所有卡片
*   上传预览页显示"将写入/将覆盖"的清晰描述
*   MERGE 和 OVERWRITE 两种策略行为正确
*   导出的 Excel 可以再次导入（闭环）
*   单元格格式错误（如日期格式不对）给出具体错误提示

#### 关键决策点
*   **卡片六的自动计算**：用户在 Excel 里只填 benchmark_value + percentage，系统导入时自动计算 overall_materiality 等字段
*   **MERGE 策略的空值判定**：MVP 简化为"现有值为 None / 空字符串即视为空"
*   **关联方明细的合并**：OVERWRITE 时先删除所有现有关联方再插入；MERGE 时按 `(party_legal_name, relationship_type)` 去重后插入

#### 风险提示
*   **坑 1**：openpyxl 读 Sheet 时如果 Sheet 名有特殊字符可能报错，建议 Sheet 名全英文前缀或纯数字前缀（如 `01_项目概况` 而不是 `项目概况01`）
*   **坑 2**：Decimal 字段从 Excel 读出来可能是 float，要 `Decimal(str(value))` 转换
*   **坑 3**：Excel 单元格合并会导致 pandas 读到 NaN，要特别处理
*   **坑 4**：关联方的百分比字段，用户可能填"60%"字符串而不是 0.6，要做兼容解析

#### 本阶段预估工作量
8-12 个工作日。Excel 导入导出框架做得好的话，能服务整个项目多次复用，值得投入时间。

---

### 阶段 3：TB 上传与四级映射引擎

#### 目标
**这是 MVP 最硬的骨头，也是 Demo 的"魔法时刻 ①"**。实现一个能处理真实脏 TB 的解析与映射引擎。

#### 可演示切片
*   进入项目详情页，点击"上传 TB"
*   选择一个真实的 TB Excel 文件（从金蝶/用友导出的那种乱糟糟格式）
*   上传后系统 2-3 秒内解析完成
*   跳转到映射审核页
*   表格显示所有 TB 行，每行标注映射颜色（绿/蓝/黄/橙）
*   绿色/蓝色自动映射，黄色需 PM 手工选择标准科目
*   PM 处理完所有黄色项后，点击"保存入库"
*   返回项目详情页，看到 TB 已入库

#### 前置依赖
阶段 0-2 完成。

#### 任务列表

**3.1 数据模型**

按第 3.8、3.9、3.10 节添加：
*   `tb/models.py`：`ImportBatch`、`TBLine`
*   `standards/models.py`：`StandardLine`
*   `mapping/models.py`：`AccountMapping`

**3.2 91 项 CAS 标准科目数据**

创建 `standards/fixtures/cas_91_lines.json`（需要提前准备好数据）：

```json
[
  {
    "model": "standards.StandardLine",
    "pk": 1,
    "fields": {
      "accounting_standard": "CAS",
      "code": "A01",
      "name": "货币资金",
      "category": "ASSET",
      "display_order": 1,
      "is_active": true
    }
  },
  ...
]
```

**数据来源：** 按 CAS 企业会计准则资产负债表 + 利润表 + 其他综合收益附录编制，共 91 项。可以参考上市公司年报附注 —— 各大所 A1 表结构基本一致。

灌库命令：
```bash
python manage.py loaddata standards/fixtures/cas_91_lines.json
```

**3.3 字典数据（硬编码）**

创建 `dicts/synonyms.py`、`dicts/keywords.py`、`dicts/code_prefixes.py`：

```python
# dicts/synonyms.py
# TB 列名同义词字典
# 格式: {标准列名: [同义词列表]}

OPENING_BALANCE_SYNONYMS = [
    '期初余额', '期初数', '年初数', '年初余额', '上期余额',
    '期初', '年初', '上年期末', '上期期末',
]

PERIOD_DEBIT_SYNONYMS = [
    '本期借方发生', '借方发生额', '本期借方', '借方累计',
    '借方合计', '累计借方', '本年借方',
]

PERIOD_CREDIT_SYNONYMS = [
    '本期贷方发生', '贷方发生额', '本期贷方', '贷方累计',
    '贷方合计', '累计贷方', '本年贷方',
]

CLOSING_BALANCE_SYNONYMS = [
    '期末余额', '期末数', '本期期末', '期末',
    '年末余额', '年末数',
]

ACCOUNT_CODE_SYNONYMS = [
    '科目编码', '科目代码', '科目号', '编号', '代码',
]

ACCOUNT_NAME_SYNONYMS = [
    '科目名称', '科目', '名称', '会计科目',
]

# 总计 300+ 条，覆盖金蝶、用友各版本的命名差异
```

```python
# dicts/keywords.py
# 标准科目关键词字典
# 格式: {标准项目编码: [关键词列表]}

KEYWORD_TO_STANDARD = {
    'A01': [  # 货币资金
        '库存现金', '现金', '银行存款', '其他货币资金', '零用金',
        '备用金', '外币现金', '本票', '汇票',
    ],
    'A02': [  # 交易性金融资产
        '交易性金融资产', '短期投资', '持有待售',
    ],
    'A04': [  # 应收票据
        '应收票据', '银行承兑汇票', '商业承兑汇票',
    ],
    'A05': [  # 应收账款
        '应收账款', '应收货款', '应收销售款',
    ],
    # ... 150+ 条
}
```

```python
# dicts/code_prefixes.py
# 编码前缀 → 标准科目
CODE_PREFIX_TO_STANDARD = {
    '1001': 'A01',  # 库存现金 → 货币资金
    '1002': 'A01',  # 银行存款 → 货币资金
    '1012': 'A01',  # 其他货币资金 → 货币资金
    '1101': 'A02',  # 交易性金融资产
    '1121': 'A04',  # 应收票据
    '1122': 'A05',  # 应收账款
    # ... 完整企业会计科目表
}
```

**3.4 TB 解析引擎**

创建 `tb/parsers/` 下的各个解析器：

`tb/parsers/header_scanner.py`：
```python
def scan_header_row(ws, max_rows: int = 30) -> int:
    """扫描前 N 行，返回表头所在行号（0-indexed）。
    
    判断标准：该行至少命中 2 个同义词字典的列名（如同时有"科目名称"和"期末余额"）。
    """
```

`tb/parsers/synonym_mapper.py`：
```python
def map_columns(header_cells: list[str]) -> dict[str, int]:
    """将 Excel 表头列名映射到标准字段名。
    
    Returns:
        {'opening_balance': 2, 'period_debit': 3, ...}
    """
```

`tb/parsers/total_row_filter.py`：
```python
TOTAL_ROW_KEYWORDS = ['合计', '小计', '总计', '本页合计', '汇总', '本页小计']

def is_total_row(row_values: list) -> bool:
    """判断是否为合计/小计行。"""
```

`tb/parsers/hierarchy_inferrer.py`：
```python
def infer_account_level(account_code: str) -> int:
    """基于科目编码推断层级。
    
    规则：
    - 带点号如 '1001.01' → 按点号分段数
    - 无点号，按编码长度：4 位=1 级，6 位=2 级，8 位=3 级
    """

def build_parent_links(lines: list[dict]) -> list[dict]:
    """为每行找 parent（上级科目）。"""
```

`tb/parsers/merged_header_flattener.py`：
```python
def flatten_merged_headers(ws, header_row: int) -> list[str]:
    """处理两行合并表头，如'本期发生'下分'借方/贷方'，拍平为 ['本期发生_借方', '本期发生_贷方']。"""
```

`tb/parsers/tb_parser.py`（总入口）：
```python
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import openpyxl

@dataclass
class ParsedTBRow:
    row_index: int
    client_account_code: str
    client_account_name: str
    opening_balance: Decimal
    period_debit: Decimal
    period_credit: Decimal
    closing_balance: Decimal

@dataclass
class ParseDiagnostic:
    total_rows_scanned: int
    header_row_index: int
    filtered_total_rows: int
    warnings: list[str]

@dataclass
class ParseResult:
    rows: list[ParsedTBRow]
    diagnostic: ParseDiagnostic


class TBParser:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def parse(self) -> ParseResult:
        """流式解析 TB。
        
        金额规范化：所有 Decimal 读入后立即：
            Decimal(str(value)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        """
        # 1. 打开 workbook (openpyxl read_only=True)
        # 2. 扫描表头
        # 3. 列名映射
        # 4. 逐行读取，过滤合计行
        # 5. 推断层级、建立父子关系
        # 6. 金额规范化
        # 7. 返回结果
```

**3.5 映射引擎**

创建 `tb/services/mapping_engine.py`：

```python
from dataclasses import dataclass
from enum import Enum


class MappingColor(str, Enum):
    BLUE = 'BLUE'
    GREEN = 'GREEN'
    YELLOW = 'YELLOW'
    ORANGE = 'ORANGE'


@dataclass
class MappingDecision:
    tb_line: TBLine
    standard_line_id: int | None
    source: str | None  # HIST / KEYWORD / PREFIX / None
    color: MappingColor
    warning: str | None


class MappingEngine:
    def __init__(self, engagement: Engagement):
        self.engagement = engagement
        self.client = engagement.client
        self.std = engagement.accounting_standard

    def execute(self, tb_lines: list[TBLine]) -> list[MappingDecision]:
        decisions = []
        for line in tb_lines:
            decision = self._try_historical_match(line)
            if not decision:
                decision = self._try_keyword_match(line)
            if not decision:
                decision = self._try_prefix_match(line)
            if not decision:
                decision = MappingDecision(
                    tb_line=line, standard_line_id=None,
                    source=None, color=MappingColor.YELLOW, warning=None,
                )
            decisions.append(decision)
        return decisions

    def _try_historical_match(self, line: TBLine) -> MappingDecision | None:
        """优先级 1：查 AccountMapping 表。"""
        try:
            mapping = AccountMapping.objects.get(
                client=self.client,
                accounting_standard=self.std,
                client_account_code=line.client_account_code,
            )
            # MVP 阶段简化：不做 Levenshtein 校验（工程文档 §12.1 内容延后）
            return MappingDecision(
                tb_line=line,
                standard_line_id=mapping.standard_line_id,
                source='HIST',
                color=MappingColor.BLUE,
                warning=None,
            )
        except AccountMapping.DoesNotExist:
            return None

    def _try_keyword_match(self, line: TBLine) -> MappingDecision | None:
        """优先级 2：关键词字典匹配。"""
        from dicts.keywords import KEYWORD_TO_STANDARD
        for std_code, keywords in KEYWORD_TO_STANDARD.items():
            for kw in keywords:
                if kw in line.client_account_name:
                    std_line = StandardLine.objects.get(
                        accounting_standard=self.std, code=std_code
                    )
                    return MappingDecision(
                        tb_line=line,
                        standard_line_id=std_line.id,
                        source='KEYWORD',
                        color=MappingColor.GREEN,
                        warning=None,
                    )
        return None

    def _try_prefix_match(self, line: TBLine) -> MappingDecision | None:
        """优先级 3：编码前缀匹配。"""
        from dicts.code_prefixes import CODE_PREFIX_TO_STANDARD
        code = line.client_account_code
        for prefix_len in [4, 3]:
            prefix = code[:prefix_len]
            if prefix in CODE_PREFIX_TO_STANDARD:
                std_code = CODE_PREFIX_TO_STANDARD[prefix]
                std_line = StandardLine.objects.get(
                    accounting_standard=self.std, code=std_code
                )
                return MappingDecision(
                    tb_line=line,
                    standard_line_id=std_line.id,
                    source='PREFIX',
                    color=MappingColor.GREEN,
                    warning=None,
                )
        return None
```

**3.6 TB 上传视图与映射审核页**

*   `tb/views.py`：
    *   `tb_upload_view`：文件上传入口
    *   `tb_review_view`：映射审核页（表格 + 下拉框）
    *   `tb_line_update_view`：单行修改映射（HTMX PATCH）
    *   `tb_save_view`：确认保存（固化 AccountMapping）
*   `templates/tb/review.html`：映射审核页
    *   用 HTML 表格（不用 AG Grid，MVP 够用）
    *   每行颜色背景（`bg-green-50` / `bg-blue-50` / `bg-yellow-50` / `bg-orange-50`）
    *   黄色行的"标准科目"列是下拉框（显示 91 项 CAS）
    *   绿色/蓝色行的下拉框也可手动修改（修改后变为紫色"人工覆盖"标识）
    *   顶部有汇总栏：总计 N 行，蓝 X / 绿 Y / 黄 Z
    *   "展开 / 折叠"开关切换是否显示所有明细（默认只显示一级科目）

**3.7 保存入库流程**

`tb_save_view` 完成以下动作：
1.  检查是否还有黄色未处理项，若有则阻止保存
2.  标记当前 ImportBatch 为 `SAVED`，`is_active=True`
3.  把原来的活跃 batch 置为 `SUPERSEDED`（如果有）
4.  对每条 TBLine 的最终映射，写入/更新 `AccountMapping`（建立跨年记忆）
5.  返回项目详情页

**3.8 集成测试**

创建 `tests/integration/test_tb_parsing.py`，用 2-3 个真实 TB 样本测试端到端流程。

#### 验收标准
*   上传一个 xlsx 格式的 TB，能解析出行数
*   上传一个 xls 格式的老版 TB，也能解析
*   表头扫描能定位到真实表头（即便前面有空行、标题行）
*   同义词字典能识别出金蝶、用友常见的列名差异
*   合计行被正确过滤
*   两行合并表头被正确拍平
*   科目层级自动推断正确
*   映射引擎正确执行四级降级
*   同一客户第二次上传 TB，历史映射被自动带入（蓝色）
*   PM 修改一个黄色项为"货币资金"后，保存入库
*   下次再上传同样的 TB，这一行会自动变蓝（映射记忆生效）

#### 关键决策点
*   **Demo 的 TB 样本选择**：提前准备 2-3 份真实 TB（最好来自金蝶 K3、用友 U8），确保解析效果
*   **字典的范围**：MVP 阶段 300 条同义词 + 150 条关键词够用了，不要追求 600 条
*   **历史记忆的"跨项目"边界**：按工程文档，绑定 `同客户 + 同准则 + 同科目编码`，MVP 保持一致

#### 风险提示
*   **坑 1**：xls 格式必须用 xlrd 1.2.0，不能升级到新版
*   **坑 2**：pandas 读 Excel 时类型推断可能出错（如把"000123"识别成数字 123），要强制 `dtype=str` 再转
*   **坑 3**：合并单元格读取时，只有左上角格子有值，其他是 None，要特殊处理
*   **坑 4**：金额列有时会有"-"、"*"、"N/A"等非数字字符，解析时要兜底为 0 并记录警告
*   **坑 5**：科目编码可能带空格或中文"·"分隔符，要统一清洗
*   **坑 6**：openpyxl 的 `read_only=True` 模式下某些操作不支持（如合并单元格查询），这时退化为普通模式但注意内存

#### 本阶段预估工作量
15-20 个工作日。这是 MVP 最大的一块，不要急。

---

### 阶段 4：明细账上传与存储

#### 目标
实现明细账上传、解析、入库。为阶段 5 的底稿填充（前五大、账龄等聚合）准备数据源。

#### 可演示切片
*   进入项目详情页，点击"上传明细账"
*   选择一个明细账 Excel 文件（单文件或按科目拆分的多文件）
*   系统解析后显示"已导入 X 条凭证流水"
*   可以在管理界面查看凭证明细

#### 前置依赖
阶段 3 完成。

#### 任务列表

**4.1 数据模型**

按第 3.11 节添加：
*   `vouchers/models.py`：`VoucherUploadBatch`、`VoucherLine`

**4.2 明细账解析器**

创建 `vouchers/parsers/voucher_parser.py`：

与 TB 解析器类似，但专门处理凭证流水格式：

```python
@dataclass
class ParsedVoucherRow:
    row_index: int
    voucher_date: date
    voucher_no: str
    summary: str
    account_code: str
    account_path: str  # 科目全路径，包含辅助核算
    debit_amount: Decimal
    credit_amount: Decimal
    balance: Decimal
    counterparty: str | None = None


class VoucherParser:
    def parse(self, file_path: str) -> list[ParsedVoucherRow]:
        """流式读取 Excel 明细账。
        
        支持常见格式：
        - 金蝶导出的"序时账"
        - 用友导出的"总账明细账"
        - 辅助核算字段合并在科目名或作为单独列
        """
```

**4.3 明细账上传视图**

*   `vouchers/views.py`：
    *   `voucher_upload_view`：支持多文件上传
    *   `voucher_list_view`：按批次查看（管理用）
*   前端支持：
    *   HTML `<input type="file" multiple>`
    *   选中文件后显示文件名列表
    *   每个文件单独 `VoucherUploadBatch`

**4.4 科目映射关联**

明细账的 `account_code` 需要和 TB 的 `TBLine.client_account_code` 匹配，这样在底稿填充时才能按标准科目聚合。

*   入库时记录 `account_code`，不直接关联 TBLine（因为可能有明细账没有 TB 对应）
*   底稿填充时通过 `AccountMapping` 表查映射关系

#### 验收标准
*   能上传一个几千行的明细账 xlsx
*   能上传多个按科目拆分的明细账文件（如"1001 现金.xlsx"、"1002 银行存款.xlsx"）
*   每批显示行数
*   数据库里 VoucherLine 按项目正确关联
*   Django Admin 能查看明细账数据

#### 关键决策点
*   **明细账的"按科目拆分"场景**：MVP 阶段不做强制的拆分引导，上传多文件系统自动处理
*   **大文件性能**：MVP 不做异步任务。文件超过 5 万行时可能较慢（30-60 秒），Demo 时用 1-2 万行的样本
*   **科目路径的格式**：金蝶的辅助核算（如"1221.01.客户A"）直接存整个路径，不做进一步拆分

#### 风险提示
*   **坑 1**：明细账的日期列格式混乱（2024/1/1、2024-01-01、20240101），要统一解析
*   **坑 2**：凭证号可能是数字，导入后类型混乱，强制 str
*   **坑 3**：金蝶导出的明细账没有"对方科目"字段，`counterparty` 可能为空
*   **坑 4**：大文件（10 万行以上）用 `bulk_create(batch_size=1000)` 分批插入，避免 SQL 超长

#### 本阶段预估工作量
5-7 个工作日。解析引擎复用阶段 3 的思路，能快速落地。
---

### 阶段 5：底稿模板管理与批量生成

#### 目标
**Demo 的"魔法时刻 ③"**。实现底稿模板的上传、槽位解析、批量填充与 ZIP 导出。

#### 可演示切片
*   进入"底稿模板管理"页，看到预先上传的 2-3 份底稿模板（如 A1 货币资金、B1 应收账款）
*   每份模板显示识别出的槽位列表
*   进入某个项目，点击"生成底稿"
*   勾选要生成的底稿（如 A1 和 B1）
*   点击"批量生成"
*   几秒后下载一个 ZIP 包
*   打开 ZIP，每份底稿已填好审定数、会计科目余额等数据
*   合并单元格、字体、颜色、公式都完整保留

#### 前置依赖
阶段 3 完成（TB 映射入库）。

#### 任务列表

**5.1 数据模型**

按第 3.12 节添加：
*   `templates_wp/models.py`：`WorkingPaperTemplate`、`GeneratedWorkingPaper`

**5.2 槽位命名规范**

定义一套标准的槽位命名规则，未来所有模板都按此规范标注：

```
{{[范围].[属性]}}

范围规则：
- std:A01              标准科目 A01（货币资金）
- engagement           当前项目基本信息
- client               客户信息
- card1 / card6        风险评估卡片
- ledger:1001          明细账科目 1001
- aje                  审计调整汇总

属性规则：
- amount:opening       期初余额
- amount:closing       期末未审定数
- amount:audited       期末审定数（= 未审 ± AJE）
- amount:debit         本期借方
- amount:credit        本期贷方

示例：
{{std:A01.amount:closing}}      货币资金期末未审定数
{{std:A01.amount:audited}}      货币资金期末审定数
{{engagement.name}}             项目名称
{{client.legal_name}}           客户法定全称
{{card6.overall_materiality}}   总体重要性水平
{{ledger:1001.top5_counterparties}}  1001 科目前五大往来
```

**5.3 槽位解析器**

创建 `templates_wp/services/slot_parser.py`：

```python
import re
import openpyxl
from dataclasses import dataclass

SLOT_PATTERN = re.compile(r'\{\{([^}]+)\}\}')


@dataclass
class DetectedSlot:
    sheet_name: str
    cell_ref: str  # 如 'C15'
    slot_expression: str  # 如 'std:A01.amount:closing'
    original_value: str  # 原单元格的完整字符串（可能是 "期末数: {{...}}"）


def parse_template_slots(template_file_path: str) -> list[DetectedSlot]:
    """扫描 Excel 模板，识别所有 {{...}} 槽位。
    
    使用 openpyxl 只读模式遍历所有 sheet 的所有单元格，正则匹配 {{...}}。
    """
    wb = openpyxl.load_workbook(template_file_path, read_only=True, data_only=False)
    slots = []
    for sheet in wb.worksheets:
        for row in sheet.iter_rows():
            for cell in row:
                if cell.value and isinstance(cell.value, str):
                    matches = SLOT_PATTERN.findall(cell.value)
                    for m in matches:
                        slots.append(DetectedSlot(
                            sheet_name=sheet.title,
                            cell_ref=cell.coordinate,
                            slot_expression=m.strip(),
                            original_value=cell.value,
                        ))
    wb.close()
    return slots
```

**5.4 模板上传视图**

*   `templates_wp/views.py`：
    *   `template_list_view`：已上传的模板列表
    *   `template_upload_view`：上传模板 + 自动解析槽位
    *   `template_detail_view`：查看槽位清单 + 重新解析
*   上传时：
    1.  保存文件到 `media/template_uploads/`
    2.  调用 `parse_template_slots` 识别槽位
    3.  写入 `WorkingPaperTemplate.detected_slots` 字段（JSON）
    4.  显示识别结果（PM 可确认或手动调整）

**5.5 数据源接口（核心）**

创建 `templates_wp/services/data_providers.py`，为不同槽位范围提供数据：

```python
from abc import ABC, abstractmethod
from decimal import Decimal


class SlotDataProvider(ABC):
    """槽位数据提供者的基类。"""
    scope_prefix: str  # 如 'std' / 'engagement' / 'ledger'

    @abstractmethod
    def resolve(self, engagement, rest: str) -> any:
        """解析槽位的右半部分，返回值。
        
        例如对 std:A01.amount:closing：
        - scope = 'std', rest = 'A01.amount:closing'
        - 此方法返回 Decimal 值
        """


class StandardLineProvider(SlotDataProvider):
    scope_prefix = 'std'

    def resolve(self, engagement, rest: str) -> Decimal:
        # rest = 'A01.amount:closing'
        std_code, attr = rest.split('.', 1)
        # attr = 'amount:closing'
        prop_type, prop_name = attr.split(':', 1)
        
        if prop_type == 'amount':
            # 聚合所有映射到 std_code 的 TBLine
            std_line = StandardLine.objects.get(
                accounting_standard=engagement.accounting_standard, code=std_code
            )
            # 当前活跃的 import batch
            batch = ImportBatch.objects.filter(
                engagement=engagement, is_active=True, status='SAVED'
            ).first()
            if not batch:
                return Decimal('0.00')
            
            tb_lines = TBLine.objects.filter(
                import_batch=batch, standard_line=std_line
            )
            
            if prop_name == 'closing':
                return sum(l.closing_balance for l in tb_lines)
            elif prop_name == 'opening':
                return sum(l.opening_balance for l in tb_lines)
            elif prop_name == 'debit':
                return sum(l.period_debit for l in tb_lines)
            elif prop_name == 'credit':
                return sum(l.period_credit for l in tb_lines)
            elif prop_name == 'audited':
                # 审定数 = 未审 ± 生效 AJE
                unaudited = sum(l.closing_balance for l in tb_lines)
                aje_impact = calculate_aje_impact(engagement, std_line)  # 另写
                return unaudited + aje_impact
        ...


class EngagementProvider(SlotDataProvider):
    scope_prefix = 'engagement'
    
    def resolve(self, engagement, rest: str) -> str:
        # rest = 'name' / 'no' / 'period_start' ...
        if rest == 'name':
            return engagement.engagement_name
        if rest == 'no':
            return engagement.engagement_no
        # ...


class ClientProvider(SlotDataProvider):
    scope_prefix = 'client'
    # 类似实现


class CardProvider(SlotDataProvider):
    scope_prefix = 'card1'  # 子类分别处理各张卡片
    # 从 EngagementCard.content 读取


class MaterialityProvider(SlotDataProvider):
    scope_prefix = 'card6'
    # 读 MaterialityConfig


class LedgerProvider(SlotDataProvider):
    scope_prefix = 'ledger'
    # 从 VoucherLine 聚合：前五大往来、账龄、按月汇总等
    # MVP 阶段先实现基础的："按科目汇总"、"前五大 counterparty"


# 数据提供者注册表
PROVIDERS = [
    StandardLineProvider(),
    EngagementProvider(),
    ClientProvider(),
    MaterialityProvider(),
    LedgerProvider(),
    # ... 按需扩展
]


def resolve_slot(engagement, slot_expression: str) -> any:
    """解析槽位表达式，返回实际值。"""
    scope, rest = slot_expression.split(':', 1) if ':' in slot_expression else (slot_expression, '')
    for provider in PROVIDERS:
        if provider.scope_prefix == scope:
            return provider.resolve(engagement, rest)
    raise SlotNotFoundError(f'未知槽位范围: {scope}')
```

**5.6 模板填充引擎**

创建 `templates_wp/services/template_filler.py`：

```python
import openpyxl
from decimal import Decimal


def fill_template(
    template_file_path: str,
    slots: list[DetectedSlot],
    engagement,
) -> bytes:
    """填充一份 Excel 模板，返回填好后的文件字节流。
    
    关键：保留模板原有格式（合并单元格、颜色、字体、边框、公式等）。
    """
    wb = openpyxl.load_workbook(template_file_path)  # 注意不用 read_only
    
    filled_slots_snapshot = {}
    
    for slot in slots:
        ws = wb[slot.sheet_name]
        cell = ws[slot.cell_ref]
        
        # 解析槽位值
        try:
            value = resolve_slot(engagement, slot.slot_expression)
        except SlotNotFoundError:
            value = f'[未识别: {slot.slot_expression}]'
        
        # 处理原单元格文本模式
        # 如果整个单元格就是一个槽位（如 "{{std:A01.amount:closing}}"），直接替换为值
        # 如果是嵌入的（如 "期末数: {{...}} 元"），则做字符串替换
        if cell.value.strip() == '{{' + slot.slot_expression + '}}':
            cell.value = value  # 保留数字类型
        else:
            cell.value = cell.value.replace(
                '{{' + slot.slot_expression + '}}',
                str(value) if value is not None else '',
            )
        
        filled_slots_snapshot[slot.slot_expression] = str(value)
    
    # 输出为字节流
    from io import BytesIO
    buffer = BytesIO()
    wb.save(buffer)
    return buffer.getvalue()
```

**5.7 批量生成与 ZIP 导出**

创建 `templates_wp/services/batch_generator.py`：

```python
import zipfile
from io import BytesIO
from datetime import datetime


def generate_batch(
    engagement,
    template_ids: list[int],
) -> bytes:
    """对指定项目批量生成多份底稿，打包为 ZIP 返回。"""
    buffer = BytesIO()
    
    with zipfile.ZipFile(buffer, 'w', zipfile.ZIP_DEFLATED) as zf:
        for tid in template_ids:
            template = WorkingPaperTemplate.objects.get(id=tid)
            slots = [DetectedSlot(**s) for s in template.detected_slots]
            
            filled_bytes = fill_template(
                template.template_file.path,
                slots,
                engagement,
            )
            
            # 文件名：索引号_名称_项目编号.xlsx
            filename = f'{template.index_code}_{template.name}_{engagement.engagement_no}.xlsx'
            zf.writestr(filename, filled_bytes)
            
            # 记录生成历史
            GeneratedWorkingPaper.objects.create(
                engagement=engagement,
                template=template,
                generated_file=...,  # 保存单独文件
                filled_slots={},  # 快照
                status='GENERATED',
            )
    
    return buffer.getvalue()
```

**5.8 标准化调整分录区的追加**

在生成底稿时，**每份底稿自动追加一个标准化的"审计调整"区域**，供助理填写 AJE。

在 `fill_template` 函数末尾追加：

```python
def append_adjustment_section(wb, template_index_code: str):
    """在底稿末尾追加标准化的调整分录区域。"""
    # 如果还没有"审计调整"sheet，新建
    if '审计调整' not in wb.sheetnames:
        adj_sheet = wb.create_sheet('审计调整')
    else:
        adj_sheet = wb['审计调整']
    
    # 写入表头（固定结构，便于 AJE 提取器识别）
    headers = ['序号', '调整类型', '借方科目编码', '借方科目名称', 
               '贷方科目编码', '贷方科目名称', '金额', '调整原因']
    for col, h in enumerate(headers, 1):
        adj_sheet.cell(row=1, column=col, value=h)
    
    # 留出 20 行空白供填写
    # 加样式：边框、加粗表头
```

**5.9 模板 UI 与生成 UI**

*   `templates/templates_wp/list.html`：模板列表 + 上传按钮
*   `templates/templates_wp/detail.html`：单个模板详情（槽位清单）
*   `templates/engagements/generate_wp.html`：项目内"生成底稿"按钮
    *   勾选要生成的模板
    *   点击"批量生成"
    *   前端展示进度（同步执行，转圈圈即可）
    *   完成后自动下载 ZIP

#### 验收标准
*   上传一份 Excel 模板（内含 `{{std:A01.amount:closing}}` 等槽位）
*   系统识别出所有槽位
*   对一个已完成 TB 映射的项目，触发批量生成
*   下载的 ZIP 包含每份底稿的独立 xlsx
*   打开其中一份，对应单元格已填入正确的数字
*   模板原有的格式（合并单元格、颜色、字体、公式）全部保留
*   每份底稿末尾有"审计调整"标准 sheet，供助理填写 AJE
*   `GeneratedWorkingPaper` 记录正确生成

#### 关键决策点
*   **槽位命名规则**：一次定死，后续不要改（影响所有已标注模板）
*   **模板的准备**：Demo 前准备好 2-3 份模板，人工标注槽位。这是 Demo 前的准备工作
*   **数字格式**：openpyxl 写入 Decimal 时要设置单元格格式为数字，否则显示为文本。在 `fill_template` 里根据槽位类型设置 `cell.number_format`

#### 风险提示
*   **坑 1**：openpyxl 加载有图片 / 图表的 xlsx 时，图片可能丢失或乱序。MVP 模板尽量不要用图片。
*   **坑 2**：合并单元格的主格子（左上）有值，其他格子读取为 None，但写入时要注意不能写到被合并的格子
*   **坑 3**：公式单元格的 `cell.value` 返回公式字符串（如 `=A1+B1`），要用 `data_only=True` 模式才能拿到缓存的计算值 —— 但这样就不能保留公式，要权衡
*   **坑 4**：一个单元格可能含多个槽位（如 `期末数 {{std:A01.amount:closing}} 元，其中外币 {{std:A01.amount:foreign}}`），要做多次替换
*   **坑 5**：Decimal 转字符串时要处理精度，否则 `Decimal('1000.00')` 会显示为 `1000.00` 而不是 `1,000.00`，要看模板的单元格 number_format

#### 本阶段预估工作量
10-14 个工作日。模板填充是 Demo 的"惊喜时刻"，值得精雕。

---

### 阶段 6：底稿回传、AJE 提取、试算平衡表

#### 目标
**Demo 的"魔法时刻 ④"**。实现底稿回传上传、自动提取 AJE、生成试算平衡表（EB）。

#### 可演示切片
*   PM 把 ZIP 包通过微信发给助理（线下）
*   助理填完 A1、B1，在"审计调整"sheet 里写了 2 条 AJE
*   助理回传给 PM（线下）
*   PM 点击"上传回传底稿"，选中多个 xlsx 文件（或一个 ZIP）
*   系统扫描每份底稿的"审计调整"sheet，自动提取 AJE
*   展示提取结果（2 条 AJE），PM 审核确认
*   AJE 生效
*   点击"生成试算平衡表"
*   系统按 `未审 ± AJE = 审定` 计算，展示完整的 EB 表

#### 前置依赖
阶段 5 完成。

#### 任务列表

**6.1 数据模型**

按第 3.14 节添加：
*   `adjustments/models.py`：`AdjustmentEntry`

**6.2 回传上传视图**

*   `templates_wp/views.py` 扩展：
    *   `wp_return_upload_view`：支持多文件上传 / ZIP 上传
    *   `wp_return_preview_view`：预览提取结果
    *   `wp_return_confirm_view`：确认并生效 AJE

前端：
*   HTMX 多文件上传
*   上传后进入预览页，展示每份底稿提取出的 AJE
*   PM 可逐条勾选"接受 / 拒绝"
*   确认后批量写入 `AdjustmentEntry`

**6.3 AJE 提取器**

创建 `adjustments/services/aje_extractor.py`：

```python
import openpyxl
from decimal import Decimal


@dataclass
class ExtractedAJE:
    source_wp_file: str  # 文件名
    source_row: int
    entry_type: str  # AJE / RJE
    debit_account_code: str
    debit_account_name: str
    credit_account_code: str
    credit_account_name: str
    amount: Decimal
    description: str


def extract_from_wp_file(file_path: str) -> list[ExtractedAJE]:
    """从一份回传底稿中提取 AJE。
    
    规则：扫描名为"审计调整"的 sheet，从第 2 行开始读（第 1 行是表头）。
    标准列结构：序号 | 调整类型 | 借方科目编码 | 借方科目名称 | 贷方科目编码 | 贷方科目名称 | 金额 | 调整原因
    """
    wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)
    results = []
    
    if '审计调整' not in wb.sheetnames:
        wb.close()
        return results
    
    sheet = wb['审计调整']
    for row_idx, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
        if not row or all(v is None for v in row):
            continue  # 空行
        try:
            seq_no, entry_type, debit_code, debit_name, credit_code, credit_name, amount, description = row
        except ValueError:
            continue  # 列数不对
        
        if not amount or Decimal(str(amount)) == 0:
            continue  # 金额为空或 0
        
        results.append(ExtractedAJE(
            source_wp_file=file_path,
            source_row=row_idx,
            entry_type=entry_type or 'AJE',
            debit_account_code=str(debit_code or ''),
            debit_account_name=debit_name or '',
            credit_account_code=str(credit_code or ''),
            credit_account_name=credit_name or '',
            amount=Decimal(str(amount)).quantize(Decimal('0.01')),
            description=description or '',
        ))
    
    wb.close()
    return results
```

**6.4 匹配 TBLine 或 StandardLine**

提取出的 AJE 有客户的科目编码（如 `1221.01`），要映射到系统的 `TBLine.id`：

```python
def match_tbline(engagement, account_code: str) -> TBLine | None:
    """根据科目编码匹配项目里的 TBLine。"""
    batch = ImportBatch.objects.filter(
        engagement=engagement, is_active=True, status='SAVED'
    ).first()
    if not batch:
        return None
    
    return TBLine.objects.filter(
        import_batch=batch,
        client_account_code=account_code,
    ).first()
```

RJE 的话则匹配 `StandardLine.code`。

**6.5 审核与生效**

*   预览页：展示所有提取出的 AJE，每条带"匹配 TBLine"信息
*   如果匹配失败（客户科目编码不存在），标红，PM 手工指定
*   PM 确认后，批量创建 `AdjustmentEntry` 记录（`status='DRAFT'`）
*   PM 点击"全部生效"，批量更新为 `status='EFFECTIVE'`

**6.6 手工录入 AJE**

除了从底稿提取，MVP 也要支持手工录入（有时 PM 不走底稿直接建 AJE）：

*   `adjustments/views.py`：
    *   `aje_list_view`：AJE 列表
    *   `aje_create_view`：手工新建表单
    *   `aje_edit_view` / `aje_delete_view`：编辑 / 删除
*   表单字段：
    *   调整类型（AJE / RJE）
    *   借方科目（下拉选 TBLine 或 StandardLine）
    *   贷方科目（同上）
    *   金额
    *   调整原因

**6.7 试算平衡表生成**

创建 `adjustments/services/eb_generator.py`：

```python
@dataclass
class EBRow:
    standard_line_code: str
    standard_line_name: str
    unaudited: Decimal  # 未审数（TB 原始）
    aje_net: Decimal    # AJE 净影响
    rje_net: Decimal    # RJE 净影响
    audited: Decimal    # 审定数 = 未审 + aje + rje


def generate_eb(engagement) -> list[EBRow]:
    """生成试算平衡表。"""
    batch = ImportBatch.objects.filter(
        engagement=engagement, is_active=True, status='SAVED'
    ).first()
    if not batch:
        return []
    
    # 1. 按标准科目汇总未审数
    from django.db.models import Sum
    unaudited_by_std = TBLine.objects.filter(
        import_batch=batch
    ).values('standard_line__id', 'standard_line__code', 'standard_line__name').annotate(
        unaudited=Sum('closing_balance'),
    )
    
    # 2. 汇总生效 AJE 的净影响
    ajes = AdjustmentEntry.objects.filter(
        engagement=engagement, entry_type='AJE', status='EFFECTIVE',
    )
    aje_impact = {}  # {std_line_id: net_amount}
    for aje in ajes:
        if aje.debit_tbline and aje.debit_tbline.standard_line_id:
            aje_impact[aje.debit_tbline.standard_line_id] = (
                aje_impact.get(aje.debit_tbline.standard_line_id, Decimal('0')) + aje.amount
            )
        if aje.credit_tbline and aje.credit_tbline.standard_line_id:
            aje_impact[aje.credit_tbline.standard_line_id] = (
                aje_impact.get(aje.credit_tbline.standard_line_id, Decimal('0')) - aje.amount
            )
    
    # 3. 汇总生效 RJE
    rjes = AdjustmentEntry.objects.filter(
        engagement=engagement, entry_type='RJE', status='EFFECTIVE',
    )
    rje_impact = {}
    # 类似计算
    
    # 4. 组装结果
    results = []
    for row in unaudited_by_std:
        std_id = row['standard_line__id']
        if not std_id:
            continue
        unaudited = row['unaudited']
        aje_net = aje_impact.get(std_id, Decimal('0'))
        rje_net = rje_impact.get(std_id, Decimal('0'))
        audited = unaudited + aje_net + rje_net
        results.append(EBRow(
            standard_line_code=row['standard_line__code'],
            standard_line_name=row['standard_line__name'],
            unaudited=unaudited,
            aje_net=aje_net,
            rje_net=rje_net,
            audited=audited,
        ))
    
    return results
```

**6.8 EB 展示页**

*   `adjustments/views.py`：`eb_view`
*   `templates/adjustments/eb.html`：一张大表，按标准科目展示未审、AJE、RJE、审定
*   底部合计：资产 / 负债 / 权益 / 损益的合计与勾稽
*   支持"导出 Excel"按钮

#### 验收标准
*   上传 3 份填了 AJE 的回传底稿
*   系统提取出所有 AJE
*   PM 审核确认后，AJE 进入 EFFECTIVE 状态
*   手工也能新建 AJE
*   生成试算平衡表，未审数与 TB 一致
*   AJE 的借贷方影响正确（借方加、贷方减 ——  注意资产类科目借方增加）
*   EB 的审定数 = 未审 ± AJE ± RJE，数字无差错
*   EB 能导出为 Excel

#### 关键决策点
*   **AJE 借贷方向对净影响的计算规则**：工程上简化处理 —— 借方 TBLine 加金额、贷方 TBLine 减金额。实际审计里资产/负债/权益/损益的方向不同，MVP 阶段先做表面加减法，实际审计准确性由 PM 审核兜底
*   **失败 AJE 的处理**：提取出来但未匹配到 TBLine 的 AJE，不进入 `AdjustmentEntry` 表，但在预览页让 PM 手工指定
*   **预提取 vs 即时提取**：MVP 选"上传时即时提取"，不做后台异步

#### 风险提示
*   **坑 1**：回传底稿里的"审计调整" sheet 名字，助理可能改成"调整分录"、"AJE"等，要做兼容识别（扫描 sheet 名含"调整"关键词的）
*   **坑 2**：助理可能在表格里多加或少加列，要强制模板约束 —— 下发底稿时就把这个 sheet 的列结构固定好
*   **坑 3**：金额列可能有中文逗号"，"或千分位"1,000"，要清洗
*   **坑 4**：借贷方向的处理 —— 工程文档里讲过资产类科目借增贷减、负债类借减贷增。MVP 阶段**不按方向区分**，统一"借方加金额、贷方减金额"，EB 展示时由 PM 自己判断合理性

#### 本阶段预估工作量
10-14 个工作日。

---

### 阶段 7：报告模板与 Word 报告生成

#### 目标
**Demo 的"魔法时刻 ⑤"**。实现 Word 审计报告的自动生成。

#### 可演示切片
*   进入"报告模板管理"，上传 1 份预先准备的 Word 审计报告模板（含 `{{engagement.name}}`、`{{std:A01.amount:audited}}` 等 Jinja2 语法）
*   进入某个项目（已完成 TB 映射 + AJE 审核），点击"生成审计报告"
*   系统用 docxtpl 填充模板
*   下载生成的 Word 文件
*   打开 Word 看到：
    *   封面填了客户名、项目编号、报告日期
    *   资产负债表项目填了审定数
    *   利润表项目填了审定数
    *   附注表格（至少展示资产负债表主表）填了数字
    *   文字段（如审计意见段、日期段）填了

#### 前置依赖
阶段 6 完成（EB 生成）。

#### 任务列表

**7.1 数据模型**

按第 3.13 节添加：
*   `templates_rpt/models.py`：`ReportTemplate`、`GeneratedReport`

**7.2 docxtpl 语法规范**

docxtpl 使用 Jinja2 语法：

```
文本变量：
  {{ engagement.name }}              → 项目名称
  {{ engagement.snapshot_legal_name }} → 客户法定全称
  {{ report_date }}                  → 报告日期

数字变量：
  {{ std_A01_audited }}              → 货币资金审定数
  {{ std_A05_audited }}              → 应收账款审定数
  (在渲染上下文中提前准备好所有标准科目的审定数作为扁平变量)

循环（用于动态表格）：
  {%tr for row in balance_sheet %}
  | {{ row.code }} | {{ row.name }} | {{ row.audited }} |
  {%tr endfor %}
  
  （docxtpl 会自动展开表格行）

条件：
  {%p if engagement.opinion_type == 'UNQUALIFIED' %}无保留意见{%p endif %}

格式化（需在渲染时用 Jinja2 filter）：
  {{ std_A01_audited|thousand_sep }}  → 千分位
```

**7.3 报告上下文构造器**

创建 `templates_rpt/services/report_context.py`：

```python
def build_report_context(engagement) -> dict:
    """构造传给 docxtpl 的 context 字典。"""
    context = {}
    
    # 项目信息
    context['engagement'] = engagement
    context['client'] = engagement.client
    context['report_date'] = date.today().strftime('%Y年%m月%d日')
    
    # 所有标准科目的审定数（扁平 key）
    eb_rows = generate_eb(engagement)
    for row in eb_rows:
        context[f'std_{row.standard_line_code}_audited'] = row.audited
        context[f'std_{row.standard_line_code}_unaudited'] = row.unaudited
    
    # 重要性水平
    try:
        context['materiality'] = engagement.materiality
    except MaterialityConfig.DoesNotExist:
        context['materiality'] = None
    
    # 卡片数据
    for card in engagement.cards.all():
        context[f'{card.card_type.lower()}'] = card.content
    
    # 关联方清单
    context['related_parties'] = list(engagement.related_parties.all().values())
    
    # 主表数据（资产负债表、利润表、股东权益变动表等）
    context['balance_sheet'] = build_balance_sheet(engagement)
    context['income_statement'] = build_income_statement(engagement)
    
    # 审计调整汇总
    context['adjustments'] = list(
        engagement.adjustments.filter(status='EFFECTIVE').values()
    )
    
    return context


def build_balance_sheet(engagement) -> list[dict]:
    """返回资产负债表行数据，供 docxtpl 循环。
    
    按 CAS 91 项的顺序，输出：
    [
      {'code': 'A01', 'name': '货币资金', 'audited': Decimal('100000.00'), 'unaudited': ...},
      ...
    ]
    """
```

**7.4 报告填充引擎**

创建 `templates_rpt/services/report_filler.py`：

```python
from docxtpl import DocxTemplate
from io import BytesIO


def generate_report(engagement, template_id: int) -> bytes:
    """生成审计报告 Word 文件。"""
    template = ReportTemplate.objects.get(id=template_id)
    doc = DocxTemplate(template.template_file.path)
    
    context = build_report_context(engagement)
    
    # 自定义 filter
    from jinja2 import Environment
    jinja_env = Environment()
    jinja_env.filters['thousand_sep'] = lambda x: f'{x:,.2f}' if x else '0.00'
    jinja_env.filters['cn_date'] = lambda d: d.strftime('%Y年%m月%d日') if d else ''
    
    doc.render(context, jinja_env=jinja_env)
    
    buffer = BytesIO()
    doc.save(buffer)
    return buffer.getvalue()
```

**7.5 上传与生成视图**

*   `templates_rpt/views.py`：
    *   `report_template_list_view`
    *   `report_template_upload_view`
    *   `report_generate_view`（在项目详情页触发）
*   前端：上传模板 → 识别槽位（展示检测到的变量列表）→ 生成按钮

**7.6 Demo 模板制作**

为 Demo 准备一份 Word 审计报告模板，至少包含：
*   封面：客户名、项目编号、报告日期、审计师
*   目录
*   审计报告正文（意见段、引言段、管理层责任段、审计责任段）
*   资产负债表（动态表格，循环标准科目）
*   利润表（动态表格）
*   现金流量表（可选）
*   财务报表附注（至少展示几项关键附注的结构，数字由系统填充）

#### 验收标准
*   上传一份有 Jinja2 标签的 Word 模板
*   生成的 Word 文件打开后所有变量被替换
*   动态表格（资产负债表）正确展开，每行数字对应审定数
*   格式保留（字体、段落、表格边框、页眉页脚）
*   空值字段显示为空字符串，不是 `None`
*   千分位格式正确

#### 关键决策点
*   **模板的变量名规范**：用下划线分隔，避免中文变量名（Jinja2 支持但兼容性差）
*   **数字格式化**：统一在 Jinja2 filter 里做，模板里只用 `{{ x|thousand_sep }}` 调用
*   **表格循环**：docxtpl 的 `{%tr for ... %}` 语法，只能用于整行循环，不能部分行循环

#### 风险提示
*   **坑 1**：docxtpl 对带有复杂样式的表格支持一般，模板中的表格不要用嵌套表格
*   **坑 2**：Word 里的"域"（Field）会破坏 docxtpl 解析，制作模板时要用纯文本 + `{{ }}` 语法
*   **坑 3**：中文字符在 docxtpl 的 context 里通常没问题，但模板本身保存时选 "docx" 格式，不要保存为 "doc"
*   **坑 4**：生成的文件打开时如果报错"文件损坏"，通常是模板里有未关闭的 `{%tr ... %}{%tr endfor %}` 导致

#### 本阶段预估工作量
7-10 个工作日。

---

### 阶段 8：跨项目克隆（Demo 加分项）

#### 目标
实现连续审计场景的"一键克隆去年项目配置"。⭐ Demo 加分项。

#### 可演示切片
*   进入某客户的第二年项目创建页
*   选择客户后，系统自动提示"检测到该客户有历史项目，是否克隆"
*   点击"克隆去年项目"
*   弹窗显示可克隆模块（6 张卡片、关联方、项目组配置、重要性水平等）
*   PM 勾选要克隆的模块
*   选择合并策略（合并 / 覆盖）
*   点击"一键克隆"
*   瞬间完成，所有勾选的模块被填充

#### 前置依赖
阶段 2（卡片模块）完成。

#### 任务列表

**8.1 克隆引擎**

创建 `engagements/services/clone_engine.py`：

```python
CLONE_MODULES = [
    'CARDS',              # 6 张卡片
    'RELATED_PARTIES',    # 关联方清单
    'MATERIALITY',        # 重要性水平
    'TEAM',               # 项目组
    # MAPPING_MEMORY 跨年度自动生效，不需单独克隆
]


@dataclass
class CloneOptions:
    source_engagement_id: int
    target_engagement_id: int
    modules: list[str]
    strategy: str = 'MERGE'  # MERGE / OVERWRITE


@dataclass
class CloneResult:
    cloned_modules: list[str]
    skipped_modules: list[str]
    conflicts: list[str]


def clone(options: CloneOptions) -> CloneResult:
    source = Engagement.objects.get(id=options.source_engagement_id)
    target = Engagement.objects.get(id=options.target_engagement_id)
    
    result = CloneResult(cloned_modules=[], skipped_modules=[], conflicts=[])
    
    if 'CARDS' in options.modules:
        _clone_cards(source, target, options.strategy)
        result.cloned_modules.append('CARDS')
    
    if 'RELATED_PARTIES' in options.modules:
        _clone_related_parties(source, target, options.strategy)
        result.cloned_modules.append('RELATED_PARTIES')
    
    # 自动建立 prior_engagement 关联
    target.prior_engagement = source
    target.save()
    
    return result


def _clone_cards(source, target, strategy):
    for src_card in source.cards.all():
        if strategy == 'OVERWRITE':
            target.cards.filter(card_type=src_card.card_type).delete()
            EngagementCard.objects.create(
                engagement=target,
                card_type=src_card.card_type,
                content=src_card.content.copy(),
                is_completed=src_card.is_completed,
            )
        elif strategy == 'MERGE':
            tgt_card, created = EngagementCard.objects.get_or_create(
                engagement=target, card_type=src_card.card_type,
                defaults={'content': {}, 'is_completed': False}
            )
            # 合并：空字段填入，非空字段保留
            for key, value in src_card.content.items():
                if key not in tgt_card.content or not tgt_card.content[key]:
                    tgt_card.content[key] = value
            tgt_card.save()


def _clone_related_parties(source, target, strategy):
    if strategy == 'OVERWRITE':
        target.related_parties.all().delete()
    
    for src_rp in source.related_parties.all():
        # 对 MERGE，按 (name, type) 去重
        if strategy == 'MERGE':
            exists = target.related_parties.filter(
                party_legal_name=src_rp.party_legal_name,
                relationship_type=src_rp.relationship_type,
            ).exists()
            if exists:
                continue
        
        RelatedPartyEntry.objects.create(
            engagement=target,
            party_legal_name=src_rp.party_legal_name,
            party_identifier=src_rp.party_identifier,
            relationship_type=src_rp.relationship_type,
            shareholding_ratio=src_rp.shareholding_ratio,
            period_transaction_amount=None,  # 本期金额不克隆
            notes=src_rp.notes,
        )


# 类似实现 _clone_materiality / _clone_team
```

**8.2 克隆 UI**

*   在项目创建后的详情页显示"可克隆历史项目"提示
*   点击后弹窗：
    *   显示候选源项目列表（按客户匹配）
    *   模块多选框
    *   合并策略单选
    *   预览"将克隆什么"
*   HTMX 提交 → 后端执行克隆 → 返回成功片段

**8.3 集成测试**

用 Demo 数据验证：新建第二年项目 → 克隆去年 → 6 张卡片 + 关联方 + 重要性水平全部填好。

#### 验收标准
*   克隆后，卡片数据完整复制
*   关联方列表按合并策略正确处理
*   `prior_engagement_id` 自动关联
*   不克隆的字段（如 `period_transaction_amount`）保持空
*   克隆过程事务化，失败时回滚

#### 关键决策点
*   **哪些字段不克隆**：`period_transaction_amount`（本期金额必须重填）、`planned_start_date`（时间必须重填）、`report_date`
*   **映射记忆跨年度自动生效**：`AccountMapping` 表绑定 `client + 准则 + code`，新年的 TB 上传时自动命中，不需要克隆动作

#### 风险提示
*   **坑 1**：事务管理 —— `@transaction.atomic` 装饰整个 clone 函数
*   **坑 2**：如果源项目的某卡片有 `content = None` 而不是 `{}`，MERGE 会出错

#### 本阶段预估工作量
4-6 个工作日。

---

### 阶段 9：Demo 打磨与视觉升级

#### 目标
在前 8 个阶段全部跑通后，最后 1-2 周专注于 Demo 前的打磨。

#### 任务列表

**9.1 UI 视觉升级**
*   统一配色方案（主色 Tailwind indigo / blue）
*   关键页面的间距、层次、对比度调整
*   图标（用 Heroicons 或 Lucide 的免费图标库）
*   加载动画（HTMX spinner）
*   空状态页面（无数据时的友好提示）
*   错误提示 Toast

**9.2 Demo 种子数据**

创建 `seeds/seed_demo_full.py`，一次性灌入：
*   5 家客户（含 3 家连续审计老客户）
*   10 个人员（其中 3 个 PM）
*   8 个历史项目（含完整卡片数据）
*   3 份真实 TB 样本文件
*   2 份明细账样本文件
*   3 份底稿模板（A1 货币资金、B1 应收账款、C1 存货）
*   1 份报告模板

**9.3 Demo 流程排练**

写一份 Demo 脚本（见第六章），按脚本走一遍全流程，确保每个环节流畅：
*   登录 - 3 秒
*   创建新项目 - 30 秒
*   克隆去年项目 - 10 秒（⭐ 魔法时刻）
*   上传 TB - 30 秒（⭐ 魔法时刻 ①）
*   处理黄色映射 - 60 秒
*   填卡片（用 Excel 导入）- 30 秒（⭐ 魔法时刻 ②）
*   生成底稿 - 20 秒（⭐ 魔法时刻 ③）
*   上传回传底稿 - 30 秒
*   查看 EB - 10 秒（⭐ 魔法时刻 ④）
*   生成报告 - 20 秒（⭐ 魔法时刻 ⑤）

总时长控制在 10-15 分钟。

**9.4 异常场景演练**

如果潜在买家想看"如果 TB 错了怎么办"，预先准备：
*   格式错误的 TB（错误提示友好）
*   缺少某列的 TB（引擎降级处理）
*   映射不上的科目（黄色项交互）

**9.5 性能保障**

*   所有关键操作（TB 解析、底稿生成、报告生成）在 Demo 硬件上实测：
    *   TB 解析 < 5 秒（1000 行以内）
    *   底稿生成 < 10 秒（3 份以内）
    *   报告生成 < 10 秒
*   浏览器无显眼的加载卡顿

#### 本阶段预估工作量
10-15 个工作日。
---

## 六、 Demo 脚本

以下是一个**推荐的 Demo 演示脚本**，总时长 12-15 分钟，目标是击中五个魔法时刻。脚本是"**演出稿**"，你需要在 Demo 前反复排练，确保每一步都丝滑。

### 6.1 Demo 前检查清单（Demo 前 1 小时）

*   ☐ 种子数据已导入（`python manage.py seed_demo_full` 成功）
*   ☐ Demo 用浏览器打开，登录到"PM 工作台"
*   ☐ 测试样本文件放在桌面易取位置（TB.xlsx、明细账.xlsx、回传底稿 ZIP.zip）
*   ☐ 演示环境网络稳定（测试一次 TB 上传，确保 5 秒内完成）
*   ☐ 投屏准备妥当，字体调到合适大小
*   ☐ 关闭所有弹出通知（微信、邮件、系统更新）
*   ☐ 准备应对问题的"后备方案"（见 6.3）

### 6.2 完整演示流程（12-15 分钟）

#### 开场白（1 分钟）

> "XX 总好，今天我想用 15 分钟给您演示一下我们这个系统。
> 
> 您作为审计行业的前辈，最了解 PM 们日常做一个项目的痛点 —— 客户给一个乱糟糟的 Excel，要花半天时间清洗、映射、做底稿。我们这个系统，核心就是把这些**最耗时的体力活**自动化，让 PM 专注在判断和结论上。
> 
> 我下面演示一个连续审计客户的完整作业流程，从立项到出报告。我们先看最痛的那个环节 —— TB 上传。"

#### 第 1 幕：立项与克隆（2 分钟）

**操作：**
1.  点击"新建项目"
2.  选择客户"北京某某科技有限公司"（已有历史项目）
3.  选择期间：2024 年度
4.  选择会计制度：CAS
5.  选择项目经理：我自己
6.  保存

**说辞：**
> "立项非常简单，30 秒。现在系统自动建了一个 2024 年的审计项目。
> 
> 注意看这里 —— 系统检测到这家客户去年也做过审计，所以自动提示'**可以从历史项目克隆配置**'。连续审计客户占事务所业务量的 60-70%，去年建的数据不用重做。"

**操作：** 点击"从历史项目克隆"，勾选全部模块，点"一键克隆"。

**说辞：**
> "您看，6 张风险评估卡片、20 多项关联方、8 个项目组成员配置 —— 全部瞬间填好。去年 PM 花 2-3 小时填的东西，今年 5 秒钟就继承过来了。"

**停顿 3 秒，让 Demo 吸收这个点。**

#### 第 2 幕：TB 上传与映射（3 分钟）⭐ 魔法时刻 ①

**操作：** 点击"上传 TB"，拖入一个真实的金蝶导出文件。

**说辞：**
> "下面是最硬核的环节。这个 TB 是真实客户从金蝶导出的，您看格式多乱 —— 前面有几行标题，列名是'期初余额'、'本期借方发生'，合并单元格、辅助核算行，还有一堆小计和合计。
> 
> 传统做法，PM 要打开这个 Excel，手工整理、删合计行、重新排版、对标到事务所的 A1 审定表科目 —— 每家客户至少半天时间。"

**3 秒后：系统解析完成，跳转到映射审核页。**

**说辞：**
> "您看，2 秒完成。系统自动做了几件事：
> 
> 一、**扫描了前面 30 行**定位到真正的表头
> 二、**识别了所有列名的同义词** —— 金蝶叫'本期借方发生'、用友叫'借方累计'，系统都能识别
> 三、**过滤了所有小计合计行**
> 四、**拆解了两行合并表头**
> 五、**自动映射了 80% 的科目到标准 A1 科目**
> 
> 您看这个颜色标识 —— 蓝色是'跨年记忆'，去年映射过的自动带入；绿色是'自动识别'；黄色是'需要人工确认'。PM 只要处理这 15 条黄色的就行，其他自动搞定。"

**操作：** 点击黄色行，下拉选择标准科目，处理 3 条黄色项。

**说辞：**
> "这种非标准科目，下拉选一下就行。处理完点保存。
> 
> 注意：**这次 PM 做的映射决定，会作为记忆存入系统**。明年这个客户再做审计，这些科目就自动变蓝色了 —— PM 完全不用再碰。"

#### 第 3 幕：卡片的 Excel 导入（2 分钟）⭐ 魔法时刻 ②

**说辞：**
> "刚才克隆了去年的卡片，本年有些信息要更新 —— 比如关联方发生变化、重要性水平需要按今年的数据重新设定。
> 
> 我们支持批量 Excel 导入。"

**操作：** 回到项目详情页，点"卡片 → 下载模板"，打开 Excel 展示里面的 6 个 Sheet。

**说辞：**
> "这是系统下发的模板，6 个 Sheet 对应 6 张卡片。PM 在自己的 Excel 里维护好，或者从事务所既有系统导出，一键导入就行。
> 
> (展示事先准备好的已填好 Excel)
> 
> 我把今年的修订都填在这份 Excel 里 —— 导入。"

**操作：** 上传预先准备好的 Excel，导入成功。

**说辞：**
> "您看，6 张卡片全部刷新了。注意我们采用'合并策略'—— 已有字段不覆盖，只填空值。所以克隆过来的去年信息都保留，只补充了今年新增的内容。"

#### 第 4 幕：底稿批量生成（2 分钟）⭐ 魔法时刻 ③

**操作：**
1.  回到项目详情页，展示"底稿生成"按钮
2.  点进去，勾选 A1 货币资金、B1 应收账款、C1 存货 三份底稿
3.  点击"批量生成"

**说辞：**
> "现在 TB 入库了、AJE 还没做，但底稿模板已经可以填了。我们从事务所下载了 A1、B1、C1 三份标准底稿模板。
> 
> 点击批量生成。"

**5 秒后：** 浏览器自动下载 ZIP 包。

**操作：** 打开 ZIP，双击 A1 货币资金审定表。

**说辞：**
> "您看，A1 审定表已经填了 —— 期初数、期末数、本期借方贷方，全部从 TB 里自动拉。合并单元格、格式、公式都保留。
> 
> **这是给助理的'半成品底稿'**。助理打开这个文件，只需要做判断性的工作 —— 盘点、函证、抽凭 —— 数字录入的部分系统都做好了。
> 
> 看最下面这个 Sheet，叫'审计调整'。这是系统预留的'标准化调整分录区'。助理做完测试后，如果要调整，就在这个表格里填 —— 借方、贷方、金额、原因。"

#### 第 5 幕：回传底稿与 AJE 提取（2 分钟）⭐ 魔法时刻 ④

**说辞：**
> "接下来的环节，是 PM 把这个 ZIP 包线下发给各个助理 —— 用微信、邮件、U 盘，随便。系统不管这段。
> 
> 假设助理已经填好了，回传给了 PM。我们看 PM 收到后怎么入库。"

**操作：** 点"上传回传底稿"，选中一个预先准备好的 ZIP（里面有填好 AJE 的 3 份底稿）。

**3 秒后：显示提取结果页。**

**说辞：**
> "系统自动扫描了每份底稿的'审计调整'Sheet，提取出所有调整分录 —— 5 条 AJE。您看：
> 
> - A1 底稿里有 2 条：货币资金调整减、待处理财产损溢调整增
> - B1 底稿里有 2 条：应收账款坏账计提
> - C1 底稿里有 1 条：存货跌价准备
> 
> PM 可以逐条审核，不合理的可以拒绝。"

**操作：** 全部勾选"接受"，点"确认生效"。

**操作：** 点击"生成试算平衡表"。

**说辞：**
> "AJE 生效了。现在看试算平衡表 —— 每个标准科目的'未审数 ± 调整 = 审定数'全部自动算好。"

**操作：** 展示试算平衡表，指出货币资金的审定数。

#### 第 6 幕：审计报告生成（2 分钟）⭐ 魔法时刻 ⑤

**说辞：**
> "最后一步。整个项目的数据都有了，可以出审计报告了。"

**操作：** 点击"生成审计报告"。

**5 秒后：下载 Word 文件。**

**操作：** 打开 Word，翻到封面、意见段、资产负债表、利润表。

**说辞：**
> "您看：
> - 封面填了客户名、项目编号、报告日期
> - 意见段填了
> - 资产负债表每一行填了审定数
> - 利润表填了
> - 附注的关键表格也填了
> 
> PM 拿到这份 Word，基本上只需要写意见段的实质内容和一些判断性披露，主表数字全部系统给好了。"

#### 收尾（1 分钟）

**说辞：**
> "这就是一个完整项目的流程。您看，整个链条 —— 从立项到报告初稿 —— 传统做法要 2-3 周，我们这里 15 分钟走完（当然真实项目中间有助理的现场工作时间，不是 15 分钟结束）。
> 
> **核心创造的价值** 是把 PM 从'搬数字、做格式'中解放出来，把时间花在'做判断、定意见'上。
> 
> 我们正式版会在权限控制、监管归档、多事务所部署等方面有更完整的设计。今天这个版本是想让您先看到产品**能做什么**。
> 
> 您有什么问题或者想看的环节，我可以展开演示。"

### 6.3 后备方案与 FAQ

Demo 时可能被问到的问题，预先准备话术：

**"数据安全怎么保证？"**
> "这是演示版本，正式版会有完整的权限体系和加密机制 —— 四级权限控制、操作留痕、授权管理。具体设计我们有专门的技术文档可以给您看。"

**"系统是部署在哪里的？"**
> "支持两种模式 —— 贵所可以选择在我们合规云上的 SaaS 版本，或者在贵所内网的私有化部署。正式版我们会根据贵所的 IT 环境选择。"

**"能对接我们现有的 HR、CRM 吗？"**
> "规划中。目前我们已经支持 Excel 双向导入导出，可以无缝对接贵所现有的 Excel 主表。正式版会有 API 级的 SSO、HR、CRM 集成。"

**"这个字典里没有我们用的财务软件怎么办？"**
> "我们的字典是可扩展的。实施阶段我们会针对贵所的常用客户做字典定制 —— 一般 2-3 天就能覆盖 90% 的场景。"

**"如果自动映射错了谁负责？"**
> "系统永远不会'替 PM 做决定'。每一条映射都是 PM 确认才生效 —— 您刚才看到 PM 要点击'保存入库'。**系统提供建议，PM 做判断** —— 这是审计行业的底线。"

**"合并报表能做吗？"**
> "V1 我们专注在单体审计。合并审计的底稿体系不同，我们 V2 会做。"

**"IFRS / 香港准则能支持吗？"**
> "架构上我们已经预留了 —— 只需要扩展枚举值 + 灌入新的标准科目数据。V2 会开放。"

**"定价怎么算？"**
> "按席位 + 功能套餐。具体定价可以根据贵所规模定制。我们有专门的商务团队对接。"

**如果遇到回答不了的问题：**
> "这个问题很好，我们团队内部还在讨论。我回头给您一个书面答复。"

**如果 Demo 环境出 Bug：**
*   事先准备好几张关键步骤的截图，万一现场出问题可以"降级演示"
*   最坏情况：说"看来网络有点问题，我稍后用录屏给您补充演示"

### 6.4 Demo 数据准备

为了让 Demo 有"真实感"，种子数据必须精心设计：

**客户档案（5 家）：**
1.  北京某某科技有限公司（连续审计 3 年）← Demo 主角
2.  上海某某贸易有限公司（连续审计 2 年）
3.  深圳某某制造股份有限公司（连续审计 4 年）
4.  杭州某某网络科技有限公司（首次审计）
5.  广州某某服务有限公司（连续审计 2 年）

**历史项目（8 个）：**
*   每个连续审计客户有 2-3 年的历史项目
*   每个历史项目的 6 张卡片都填好（关联方清单有 10-20 条）
*   Demo 前一晚把"北京某某科技"2023 年的项目做到"已归档"状态

**真实 TB 样本：**
*   至少 2 份真实脱敏的 TB（从金蝶 K3 和用友 U8 导出）
*   事先测试过解析效果，确保 80%+ 映射成功率
*   包含有辅助核算、合并表头等"展现能力"的特性

**底稿模板：**
*   A1 货币资金审定表（带期初期末、调整、审定、公式）
*   B1 应收账款函证汇总表（主要数据字段）
*   C1 存货盘点表（至少能填数字）

**报告模板：**
*   1 份标准审计报告 Word 模板，含封面、意见段、资产负债表、利润表、主要附注

---

## 七、 风险预案与应急

### 7.1 开发过程中的常见风险

| 风险 | 应对策略 |
|---|---|
| **数据模型中途想改** | 立即评估影响范围。如果改的是 MVP 未用字段，可以做；如果是已用字段，尽量不改。真要改，一次性改到位不做临时补丁。 |
| **TB 解析引擎识别率低** | 加样本到 `tests/fixtures/`，针对性调字典。识别率目标 80%+ 即可 Demo。 |
| **模板填充格式丢失** | 第一版就用 openpyxl 跑一遍，问题最早暴露。如果个别特殊格式丢失，把该模板做成固定格式不放入动态填充。 |
| **AJE 提取率低** | 强制助理使用系统下发的标准调整分录区，MVP 不支持"任意位置提取"。 |
| **生成的 Word 乱码或报错** | docxtpl 对 Word 的兼容性要求严格，模板用 Office Word 制作并保存为 .docx（不要 WPS 保存的 docx，可能有兼容问题）。 |
| **Demo 前一周还没跑完** | 果断砍掉阶段 8（跨项目克隆），用种子数据造假"已克隆"的状态。魔法时刻 5 个保住即可。 |

### 7.2 Demo 现场风险

| 风险 | 应对 |
|---|---|
| **网络断了** | 本地环境跑，不依赖外网。WIFI 可选，4G 备份。 |
| **上传文件失败** | 准备两份备份样本文件。 |
| **某个功能卡住** | 跳过这个环节，重点演示下一个魔法时刻。 |
| **买家中途打断问问题** | 回答后用"我们继续看下一步"拉回。不要陷入某个问题的深度争论。 |
| **投影色差导致颜色标识看不清** | 提前测试投影，必要时调整系统配色（加深黄/蓝/绿）。 |
| **买家问到 MVP 明确不做的功能** | 诚实说"这个在 V2 规划中，现在想先让您看核心闭环"，不要强撑。 |

### 7.3 开发加速技巧

既然用 AI 协作，以下技巧可以显著提速：

**1. 把本文档作为 AI 的"系统提示"**

每次开新对话时，先把本文档的第二部分（代码规约）+ 第三部分（对应模型）贴给 AI，让 AI 知道项目规约。

**2. 分模块开发，每模块一次到位**

不要"先写主流程再补错误处理"。每个函数第一次写的时候就带上：
*   类型注解
*   docstring
*   错误处理（自定义异常）
*   基础的日志

AI 写一次完整的比你写个骨架再补要快。

**3. 写完立即测**

每完成一个服务类，让 AI 帮你写 1-2 个基础集成测试（不追求单元测试覆盖率）。

**4. 出了 Bug 先让 AI 诊断**

贴错误堆栈 + 相关代码，让 AI 分析。大部分问题能在 2-3 轮对话内解决。

**5. 不要让 AI 改已有代码**

如果某个模块已经工作了，新需求写新函数或新模块，**不要让 AI 改现有代码**（会引入风格漂移和隐藏 Bug）。

**6. 保留 AI 对话记录**

关键决策的对话（数据模型选型、算法思路）保存下来，未来回忆或扩展时能快速恢复上下文。

---

## 八、 与工程文档的对应关系（升级路径）

本文档是工程文档的**MVP 子集**。未来从 MVP 升级到目标产品时，可按以下映射补全：

| MVP 章节 | 工程文档章节 | 升级时要补的内容 |
|---|---|---|
| §3 数据模型 | 工程文档 §20 DDL | 补充 AuditLog / ArchivalUnlockRequest / PlanConfig / SamplingPlan 等表 |
| §3.4 Engagement | 工程文档 §5.2 / §20.3 | 启用 archival_status / risk_tier / functional_currency 字段 |
| §3.5 EngagementCard | 工程文档 §6.2 | 如有性能需求，把卡片 JSON 字段拆出来为独立列 |
| §3.10 AccountMapping | 工程文档 §5.3 / §20.7 | 加 Levenshtein 相似度校验 |
| §5 阶段 3 TB 解析 | 工程文档 §2.1 / §12.3 | 补多币种识别、表结法/账结法容错、合并报表识别 |
| §5 阶段 4 明细账 | 工程文档 §2.2 / §12.2 | 补大文件分批上传策略 |
| §5 阶段 5 底稿生成 | 工程文档 §2.2 / §2.3 | 补数据魔方聚合引擎（前五大、账龄等） |
| §5 阶段 6 AJE | 工程文档 §5.4 / §12.1 | 补跨期滚调机制（rolled_from） |
| §5 阶段 7 报告 | 工程文档 §2.3 | 补附注的动态生成 |
| §5 阶段 9 Demo 打磨 | 工程文档 §9.9 | 替换简陋表格为 AG Grid |
| 账号 / 权限（未做） | 工程文档 §3 / §4 | 完整实现 L0/L1/L2/L3 + TOTP + Argon2 |
| 监管留痕（未做） | 工程文档 §12.5 | 补全 AuditLog 哈希链 + 归档状态机 + 监管导出包 |
| 集成生态（未做） | 战略文档 §6 | 补 SSO / HR / CRM 集成 |
| 部署合规（未做） | 工程文档 §9.5 / §13 | 切 PostgreSQL + Celery + Redis + MinIO + 合规云 |

**升级原则：**
*   **数据迁移优先无损**：新增字段留 null，不破坏已有数据
*   **API 向后兼容**：旧接口保留，新功能走新路由
*   **分支升级**：MVP 主分支保持可用，升级工作在 `v2` 分支独立进行

---

## 九、 常用命令速查

### 9.1 开发常用

```bash
# 启动开发服务器
python manage.py runserver

# 创建迁移
python manage.py makemigrations

# 执行迁移
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 灌入标准科目数据
python manage.py loaddata standards/fixtures/cas_91_lines.json

# 灌入 Demo 种子数据
python manage.py seed_demo_full

# 备份数据库
sqlite3 db.sqlite3 ".backup backup_$(date +%Y%m%d).db"

# Tailwind 实时构建
npx tailwindcss -i ./static/src/input.css -o ./static/dist/output.css --watch

# 代码格式化
black .

# 代码检查
ruff check .

# 运行测试
pytest tests/
```

### 9.2 Django Shell 常用

```python
# 调试某个业务逻辑
python manage.py shell
>>> from engagements.models import Engagement
>>> e = Engagement.objects.first()
>>> from adjustments.services.eb_generator import generate_eb
>>> eb = generate_eb(e)
>>> for row in eb: print(row)
```

### 9.3 调试技巧

```python
# 查看生成的 SQL
from django.db import connection
list(Engagement.objects.all())
print(connection.queries[-1])

# 性能分析
import time
start = time.time()
# ... 代码
print(f'耗时 {time.time() - start:.3f} 秒')

# 查看 Django 版本
python manage.py version
```

---

## 十、 文档维护约定

*   本文档在 MVP 开发过程中**持续维护**
*   每完成一个阶段，在章节开头标注"✅ 已完成"+ 实际耗时
*   发现设计遗漏，立即更新对应章节 + 在更新记录里留痕
*   Demo 前一周**全面 review**本文档，确保与实际代码一致

| 版本 | 日期 | 更新内容 |
|---|---|---|
| v1.0 | 2026-04-18 | 初版 |

---

## 文档结束

这份文档不是写完就扔的 —— 它是**你在未来 3-6 个月里每天都要翻的操作手册**。

按阶段推进，每阶段结束打一个 Git tag，每完成一个魔法时刻就录一段 Demo 视频。积累下来，你会发现产品在一点点成型。

**祝你的 MVP 一切顺利。**
