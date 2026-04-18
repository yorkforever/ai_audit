# AI Audit MVP · 阶段 1 第 1 段 —— 数据模型一次性定稿

本 zip 包含 **12 个业务 App 的完整骨架**与**17 个数据模型**。解压后按步骤操作即可完成：

- 建立所有 App 目录
- 运行数据库迁移
- Django Admin 中管理所有模型
- 为后续阶段填充业务逻辑留好位置

---

## 一、 解压到项目根目录

将本 zip 解压后，把 **12 个 App 目录**全部复制到 `D:\01 projects\ai_audit\` 下。

解压后你的项目根目录应该是这样：

```
D:\01 projects\ai_audit\
├── .env
├── .gitignore
├── manage.py
├── requirements.txt
├── README.md                     ← 阶段 0 的
├── MVP开发清单.md
├── db.sqlite3
├── ai_audit/                     ← Django 项目配置 (阶段 0)
├── venv/
├── static/
├── media/
├── templates/
├── logs/
│
├── core/                         ← 本 zip 新增
├── clients/                      ← 本 zip 新增
├── persons/                      ← 本 zip 新增
├── engagements/                  ← 本 zip 新增
├── standards/                    ← 本 zip 新增
├── mapping/                      ← 本 zip 新增
├── tb/                           ← 本 zip 新增
├── vouchers/                     ← 本 zip 新增
├── templates_wp/                 ← 本 zip 新增
├── templates_rpt/                ← 本 zip 新增
├── adjustments/                  ← 本 zip 新增
└── excel_io/                     ← 本 zip 新增
```

> **注意**：`templates_wp/` 和 `templates_rpt/` 是业务 App 的目录，不要和 Django 模板目录 `templates/` 混淆。两者是不同的东西。

---

## 二、 修改 `ai_audit/settings.py`

打开项目中已有的 `ai_audit/settings.py`，找到 `INSTALLED_APPS` 段，**完整替换**为：

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # 第三方
    'django_htmx',

    # 业务 app (阶段 1 起全部启用)
    'core',
    'clients',
    'persons',
    'standards',         # 被其他 app 依赖，要放前面
    'mapping',
    'engagements',
    'tb',
    'vouchers',
    'adjustments',
    'templates_wp',
    'templates_rpt',
    'excel_io',
]
```

另外找到 `MIDDLEWARE` 段，在末尾追加 `core.middleware.ErrorCodeMiddleware`：

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django_htmx.middleware.HtmxMiddleware',

    # 本阶段新增：统一业务异常处理
    'core.middleware.ErrorCodeMiddleware',
]
```

---

## 三、 运行迁移

在激活的 venv 环境下执行：

```powershell
python manage.py makemigrations
```

**预期输出**：每个 App 都会报告新建 migration 文件：

```
Migrations for 'clients':
  clients\migrations\0001_initial.py
    - Create model Client
Migrations for 'engagements':
  engagements\migrations\0001_initial.py
    - Create model Engagement
    - Create model EngagementCard
    - Create model MaterialityConfig
    - Create model RelatedPartyEntry
...
```

然后：

```powershell
python manage.py migrate
```

**预期输出**：每个 migration 都 OK：

```
Operations to perform:
  Apply all migrations: admin, adjustments, auth, clients, contenttypes, 
                        engagements, mapping, persons, sessions, standards,
                        tb, templates_rpt, templates_wp, vouchers
Running migrations:
  Applying clients.0001_initial... OK
  Applying standards.0001_initial... OK
  Applying persons.0001_initial... OK
  ...
```

---

## 四、 验证：访问 Django Admin

```powershell
python manage.py runserver
```

浏览器访问 `http://127.0.0.1:8000/admin/`，用阶段 0 创建的超级用户登录。

应该看到以下模块分组（中文）：

- **认证和授权** (Django 自带)
- **审计调整**
  - 调整分录
- **审计项目与卡片**
  - 关联方清单
  - 审计项目
  - 风险评估卡片
  - 重要性水平
- **底稿模板**
  - 底稿模板库
  - 生成的底稿
- **客户档案**
  - 客户
- **明细账**
  - 凭证明细
  - 明细账批次
- **人员花名册**
  - 人员
- **映射记忆**
  - 映射记忆
- **报告模板**
  - 报告模板库
  - 生成的报告
- **标准底稿科目**
  - 标准底稿科目
- **TB 上传与映射**
  - TB 导入批次
  - TB 明细行

每个模型点进去应该能正常打开（列表页空的）。

---

## 五、 验证数据库表结构

```powershell
python manage.py dbshell
```

进入 SQLite 命令行后执行：

```sql
.tables
```

应该看到约 **23 张表**（Django 自带 9 张 + 业务 17 张）：

```
adjustments_adjustmententry
auth_group
auth_group_permissions
auth_permission
auth_user
auth_user_groups
auth_user_user_permissions
clients_client
django_admin_log
django_content_type
django_migrations
django_session
engagements_engagement
engagements_engagement_assistants
engagements_engagementcard
engagements_materialityconfig
engagements_relatedpartyentry
mapping_accountmapping
persons_personpool
standards_standardline
tb_importbatch
tb_tbline
templates_rpt_generatedreport
templates_rpt_reporttemplate
templates_wp_generatedworkingpaper
templates_wp_workingpapertemplate
vouchers_voucherline
vouchers_voucheruploadbatch
```

退出：

```sql
.exit
```

---

## 六、 常见问题

### 问题 1: `makemigrations` 报错 "You are trying to change the nullable field ..."

没发生过类似情况。如果遇到，贴错误信息。

### 问题 2: `ModuleNotFoundError: No module named 'core'`

说明某个 app 目录放错位置。确认以下路径都存在：
- `D:\01 projects\ai_audit\core\__init__.py`
- `D:\01 projects\ai_audit\core\models.py`

### 问题 3: `ImportError: cannot import name 'BaseModel' from 'core.models'`

如果 core 模块初始化出错，检查 `core/models.py` 是否完整。

### 问题 4: Admin 列表页中文显示乱码

确认 `settings.py` 中 `LANGUAGE_CODE = 'zh-hans'`（阶段 0 已配）。

### 问题 5: 某些 model 注册不上 Admin

如果点进 Admin 找不到某个模块，检查对应 app 的 `admin.py` 是否用了 `@admin.register(Model)` 装饰器。

---

## 七、 本阶段结束后提交代码

```powershell
git add .
git commit -m "[stage-1-part-1] 数据模型一次性定稿：12 个 app + 17 个模型"
git tag -a v0.2-stage-1-part-1 -m "阶段 1 第 1 段：数据模型定稿"
git log --oneline
git tag
```

---

## 八、 下一步

**阶段 1 第 2 段**：为每个 app 创建最简 `urls.py` 与占位视图，建立整体导航骨架。

做完之后你会看到：
- 导航栏显示所有业务模块入口
- 每个入口点击都能打开一个"即将上线"的占位页
- 整个产品的"形状"成型

然后才进入**阶段 1 第 3 段**：客户档案 + 人员花名册 + 项目创建 3 个模块的完整 CRUD。

---

## 九、 本阶段完成的模型清单（17 个）

| App | 模型 | 用途 |
|---|---|---|
| `core` | `BaseModel` (抽象) | 所有业务模型的基类 |
| `standards` | `StandardLine` | CAS 91 项 / SME 49 项标准科目 |
| `clients` | `Client` | 客户主表 |
| `persons` | `PersonPool` | 人员花名册 |
| `engagements` | `Engagement` | 审计项目主表 |
| `engagements` | `EngagementCard` | 6 张卡片的统一存储 |
| `engagements` | `RelatedPartyEntry` | 关联方条目（卡片五） |
| `engagements` | `MaterialityConfig` | 重要性水平（卡片六） |
| `mapping` | `AccountMapping` | 跨年度映射记忆 |
| `tb` | `ImportBatch` | TB 导入批次 |
| `tb` | `TBLine` | TB 明细行 |
| `vouchers` | `VoucherUploadBatch` | 明细账上传批次 |
| `vouchers` | `VoucherLine` | 凭证明细行 |
| `templates_wp` | `WorkingPaperTemplate` | 底稿模板 |
| `templates_wp` | `GeneratedWorkingPaper` | 生成的底稿 |
| `templates_rpt` | `ReportTemplate` | 报告模板 |
| `templates_rpt` | `GeneratedReport` | 生成的报告 |
| `adjustments` | `AdjustmentEntry` | 审计调整分录 (AJE/RJE) |

**金额字段规约**：统一 `DecimalField(18, 2)`  
**比率字段规约**：`DecimalField(5, 4)`（百分比、持股比例、置信水平）

完成阶段 1 第 1 段后，所有数据库 schema 在 MVP 生命周期内**不再大幅改动**，后续每个阶段只是在 schema 上填充业务逻辑。
