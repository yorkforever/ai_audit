# AI Audit MVP

AI 驱动的审计底稿中台 - MVP 版本。

## 阶段 0 起步套件使用说明

### 1. 解压到项目目录

将本 zip 包解压到 `D:\01 projects\ai_audit\`（**与 venv 同级**）。

解压后目录结构：

```
D:\01 projects\ai_audit\
├── venv/                   ← 之前已创建的虚拟环境
├── ai_audit/               ← 本 zip 提供
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── templates/              ← 本 zip 提供（空目录）
├── static/
│   ├── src/
│   ├── dist/
│   └── vendor/
├── media/                  ← 本 zip 提供（空目录）
├── logs/                   ← 本 zip 提供（空目录）
├── .env                    ← 本 zip 提供
├── .gitignore              ← 本 zip 提供
├── manage.py               ← 本 zip 提供
├── requirements.txt        ← 本 zip 提供
└── README.md               ← 本文件
```

### 2. 安装依赖

激活 venv 后执行：

```powershell
pip install -r requirements.txt
```

如果下载慢，切换国内镜像：

```powershell
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
pip install -r requirements.txt
```

如果 xlrd==1.2.0 在镜像上找不到，单独从官方源装：

```powershell
pip install xlrd==1.2.0 --index-url https://pypi.org/simple/
```

### 3. 数据库迁移

```powershell
python manage.py migrate
```

### 4. 创建超级用户

```powershell
python manage.py createsuperuser
```

按提示输入用户名、邮箱（可跳过）、密码。

### 5. 启动开发服务器

```powershell
python manage.py runserver
```

### 6. 验证

浏览器访问：

- http://127.0.0.1:8000/ → 应显示 "你好，AI Audit"
- http://127.0.0.1:8000/admin/ → 可用刚创建的超级用户登录
- 查看 `logs/ai_audit.log` 应有日志写入

### 7. 停止服务器

按 `Ctrl + C`。

---

## 目录结构说明

- `ai_audit/`：Django 项目配置目录（settings、urls、wsgi 等）
- `templates/`：全局 HTML 模板目录
- `static/`：静态资源
  - `src/`：Tailwind CSS 源文件（后续阶段使用）
  - `dist/`：Tailwind CSS 构建产物
  - `vendor/`：第三方前端库（HTMX、Alpine.js 等）
- `media/`：用户上传文件
- `logs/`：日志文件

---

## 业务 App（后续阶段逐步添加）

按照 MVP 清单 §2.2 的目录结构，将在阶段 1 起陆续添加以下 App：

- `core`：共用基类、异常、中间件
- `clients`：客户档案
- `persons`：人员花名册
- `engagements`：项目与风险评估卡片
- `standards`：标准底稿科目（CAS 91 项）
- `mapping`：映射记忆
- `tb`：TB 上传与映射
- `vouchers`：明细账
- `templates_wp`：底稿模板
- `templates_rpt`：报告模板
- `adjustments`：审计调整
- `excel_io`：Excel 导入导出框架

---

## 下一步

阶段 0 完成后，继续进行：

1. Git 仓库初始化与首次 commit
2. 阶段 1：一次性创建所有数据模型
3. 阶段 1：完成客户档案 + 人员花名册 + 项目创建的 CRUD

详见《MVP 开发清单》。
