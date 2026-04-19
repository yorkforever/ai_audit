# AI Audit MVP · 阶段 1 第 2 段 —— 导航骨架与占位页

本段目标：让整个产品的 "**形状**" 出来 —— 顶部 5 个导航入口、欢迎首页、带功能预览的占位页、登录页。

**本段完成后的状态：**
- 产品有统一的视觉风格（Tailwind 的 Indigo 色系）
- 用户能登录、登出
- 顶部导航可点击，每个模块有带产品预览的占位页
- 所有路由结构就位，后续阶段的功能可以直接往路由里填充业务逻辑
- **还没有任何真实业务功能**（那是阶段 1 第 3 段起的工作）

---

## 一、 关键前置：下载 Tailwind CSS

阶段 1 第 2 段用 "**用法 3 预构建文件**" 方式引入 Tailwind —— 你需要**先手动下载一份**预构建的 `tailwind.min.css` 放到 `static/vendor/` 目录。

### 下载方式（任选其一）

**方式 A（推荐）：从 jsDelivr 下载最新稳定版**

浏览器打开下方链接，右键另存为 `tailwind.min.css`：

```
https://cdn.jsdelivr.net/npm/tailwindcss@3.4.0/dist/tailwind.min.css
```

（如果 3.4.0 已经不可用，访问 https://www.jsdelivr.com/package/npm/tailwindcss 看最新版本号）

**方式 B：用 PowerShell 直接下载**

```powershell
# 切换到项目目录
cd "D:\01 projects\ai_audit"

# 下载 Tailwind CSS
Invoke-WebRequest -Uri "https://cdn.jsdelivr.net/npm/tailwindcss@3.4.0/dist/tailwind.min.css" `
                  -OutFile "static\vendor\tailwind.min.css"
```

**方式 C：从 Tailwind Play CDN 下载**

浏览器打开 `https://cdn.tailwindcss.com`，另存为。

### 验证

下载完成后检查：

```powershell
ls static\vendor\tailwind.min.css
# 应该看到文件存在，大小约 300 KB - 3 MB（版本不同略有差异）
```

> **注意：** 下载的不要是 Tailwind 源码，而是 **预构建的 CSS 文件**（可直接被浏览器加载的 CSS）。如果文件打开后第一行是 `/*!`  或者 `*,::before,::after{...}` 这样的 CSS 内容，就是对的；如果打开是 `<!DOCTYPE html>` 或 JSON，就下载错了。

---

## 二、 解压到项目目录

将本 zip 解压后得到以下结构，按**文件所在路径**覆盖到 `D:\01 projects\ai_audit\` 对应位置：

```
ai_audit_stage1_part2/
├── README_stage1_part2.md        ← 本文件
│
├── ai_audit/
│   ├── urls.py                   ← 覆盖根 URL 配置
│   └── views.py                  ← 新增（首页 + 模板库 hub 视图）
│
├── templates/
│   ├── base.html                 ← 新增（全局基模板）
│   ├── home.html                 ← 新增（欢迎首页）
│   ├── partials/
│   │   ├── _nav.html             ← 新增（顶部导航）
│   │   ├── _error.html           ← 新增（HTMX 异常片段）
│   │   └── _placeholder.html     ← 新增（占位页通用模板）
│   └── registration/
│       ├── login.html            ← 新增（登录页）
│       └── logged_out.html       ← 新增（登出页）
│
├── clients/
│   ├── urls.py                   ← 新增
│   └── views.py                  ← 覆盖
├── persons/
│   ├── urls.py                   ← 新增
│   └── views.py                  ← 覆盖
├── engagements/
│   ├── urls.py                   ← 新增
│   └── views.py                  ← 覆盖
├── templates_wp/
│   ├── urls.py                   ← 新增（阶段 5 填充）
│   └── views.py                  ← 覆盖（空占位）
└── templates_rpt/
    ├── urls.py                   ← 新增（阶段 7 填充）
    └── views.py                  ← 覆盖（空占位）
```

**解压技巧（推荐）：**

1. 用 Windows 资源管理器或 7-Zip 把 zip 解压到临时目录（如 `D:\temp\stage1_part2`）
2. 把解压后的文件夹**内容**（不是文件夹本身）复制粘贴到 `D:\01 projects\ai_audit\`
3. Windows 会问是否覆盖，**全部选"替换"**

---

## 三、 修改 `ai_audit/settings.py` 补上登录相关配置

打开 `D:\01 projects\ai_audit\ai_audit\settings.py`，找到文件末尾的"登录/登出配置"部分，**替换**为：

```python
# ============================================================
# 登录/登出配置
# ============================================================
LOGIN_URL = '/accounts/login/'        # 未登录时跳转到这里
LOGIN_REDIRECT_URL = '/'              # 登录成功后跳转到首页
LOGOUT_REDIRECT_URL = '/accounts/login/'  # 登出后跳转回登录页
```

> 阶段 0 时 `LOGIN_URL` 指向 `/admin/login/`，现在改为独立的 `/accounts/login/` 登录页。

---

## 四、 验证启动

```powershell
# 激活虚拟环境（如果没激活）
cd "D:\01 projects\ai_audit"
.\venv\Scripts\activate

# 启动开发服务器
python manage.py runserver
```

### 验证清单

**逐一访问以下 URL，确认结果：**

| URL | 预期 |
|---|---|
| `http://127.0.0.1:8000/` | 未登录自动跳转到登录页 |
| `http://127.0.0.1:8000/accounts/login/` | 看到登录页（Indigo 渐变背景 + 居中登录卡片） |
| 输入阶段 0 创建的用户名密码 | 登录成功后跳转到首页 |
| `http://127.0.0.1:8000/` | 欢迎页："欢迎回来，{用户名}" + 4 个快捷入口 + 开发状态提示卡片 |
| 点击顶部"客户档案" | 客户档案占位页（带 7 条功能预览） |
| 点击顶部"人员花名册" | 人员花名册占位页 |
| 点击顶部"审计项目" | 审计项目占位页（列出完整 MVP 功能预览） |
| 点击顶部"模板库" | 模板库占位页（含底稿 + 报告两种） |
| 点击顶部右侧"登出" | 登出确认页 |
| 点击"重新登录" | 回到登录页 |

### 视觉检查

- 顶部导航栏：白底、浅灰边框、左侧 AI Audit logo + 4 个入口、右侧用户名 + 登出按钮
- 占位页：带 🚧 即将上线徽章、功能预览列表（每条有绿色勾）、返回首页链接
- 首页："开发状态提示"橙色卡片列出 0-9 阶段进度
- 登录页：Indigo 渐变背景、圆角白色卡片、自动聚焦用户名输入框

### 如果 Tailwind 样式没生效

打开浏览器开发者工具 Network 面板，刷新页面，检查：
- `/static/vendor/tailwind.min.css` 的状态应是 200
- 如果是 404，说明 CSS 文件没下载好或放错位置

---

## 五、 常见问题

### Q1: 登录后出现 `NoReverseMatch: 'templates_hub' is not a registered namespace`

说明 `ai_audit/urls.py` 没有覆盖成功。确认该文件的内容是本 zip 里的版本（含 `templates_hub_patterns`）。

### Q2: 访问占位页报 `TemplateDoesNotExist: partials/_placeholder.html`

说明 `templates/partials/_placeholder.html` 没解压到对的位置。确认该文件路径为 `D:\01 projects\ai_audit\templates\partials\_placeholder.html`。

### Q3: 顶部导航栏样式错乱（没有 flex 排版、颜色）

Tailwind CSS 没加载。检查 `static/vendor/tailwind.min.css` 文件：
- 文件存在
- 文件大小 > 100 KB
- 文件内容是 CSS（首行含 `*`、`@media` 或类似 CSS 语法）

### Q4: 浏览器显示 `CSRF verification failed` 无法登录

这通常是 cookie 问题。清除浏览器 `127.0.0.1` 的 cookie 后重试。

### Q5: `python manage.py runserver` 报 `ImportError: cannot import name 'home_view' from 'ai_audit.views'`

说明 `ai_audit/views.py` 没放好。确认文件路径为 `D:\01 projects\ai_audit\ai_audit\views.py`（与 `settings.py`、`urls.py` 同级）。

### Q6: 登出后点"重新登录"404

检查 `settings.py` 的 `LOGOUT_REDIRECT_URL = '/accounts/login/'`。

---

## 六、 本阶段结束后提交代码

```powershell
# 确认 Tailwind CSS 不被 git 跟踪（文件太大，交给 CDN 或部署时处理）
# 在 .gitignore 里加一行（如果还没）：
Add-Content .gitignore "static/vendor/tailwind.min.css"

# 查看待提交文件
git status

# 加入所有改动
git add .

# 提交
git commit -m "[stage-1-part-2] 导航骨架与占位页：5 个入口 + 登录 + 欢迎首页"

# 打 tag
git tag -a v0.3-stage-1-part-2 -m "阶段 1 第 2 段：导航骨架完成"

# 查看 tag
git log --oneline
git tag
```

> **关于 `.gitignore` 加 `tailwind.min.css`：** 下载的 Tailwind 文件体积较大（300KB-3MB），而且是公开资源，不必进 Git 历史。未来换机器时，按本 README 第一节重新下载即可。

---

## 七、 文件变更清单

本 zip 的所有文件都是"新增"或"覆盖"已存在文件。

| 路径 | 动作 | 说明 |
|---|---|---|
| `ai_audit/urls.py` | **覆盖** | 替换阶段 0 的临时 urls，注册所有业务路由 |
| `ai_audit/views.py` | **新增** | 首页 + 模板库 hub 视图 |
| `templates/base.html` | **新增** | 全局基模板 |
| `templates/home.html` | **新增** | 欢迎首页 |
| `templates/partials/_nav.html` | **新增** | 顶部导航 |
| `templates/partials/_error.html` | **新增** | HTMX 异常展示片段 |
| `templates/partials/_placeholder.html` | **新增** | 占位页通用模板 |
| `templates/registration/login.html` | **新增** | 登录页 |
| `templates/registration/logged_out.html` | **新增** | 登出确认页 |
| `clients/urls.py` | **新增** | |
| `clients/views.py` | **覆盖** | 替换阶段 1 第 1 段的空文件 |
| `persons/urls.py` | **新增** | |
| `persons/views.py` | **覆盖** | |
| `engagements/urls.py` | **新增** | |
| `engagements/views.py` | **覆盖** | |
| `templates_wp/urls.py` | **新增** | 预留空白（阶段 5 填充） |
| `templates_wp/views.py` | **覆盖** | 保持空，本阶段 hub 视图在 `ai_audit/views.py` |
| `templates_rpt/urls.py` | **新增** | 预留空白（阶段 7 填充） |
| `templates_rpt/views.py` | **覆盖** | 同上 |
| `static/vendor/README.txt` | **新增** | 提醒手动下载 Tailwind |

---

## 八、 设计决策速查

| 决策 | 选择 | 理由 |
|---|---|---|
| 占位页颗粒度 | A2（带功能预览）| Demo 时即使模块未做，也能展示未来能力 |
| 首页策略 | 方案 B（简单欢迎页）| Dashboard 延后到阶段 9，MVP 阶段避免空壳感 |
| 顶部导航入口 | 5 个（Logo + 客户 + 人员 + 项目 + 模板库）| 符合业务分域，简洁 |
| 模板库呈现 | 做法 X（聚合入口，内部 Tab）| 顶部干净，阶段 5/7 再做 Tab |
| Tailwind 引入 | 用法 3（预构建文件）| 不装 Node.js，零构建 |

---

## 九、 下一步

**阶段 1 第 3 段：客户档案 + 人员花名册 + 项目创建 3 个真实模块的完整 CRUD**

这是 MVP 第一个"真能跑"的阶段，完成后你将拥有：
- 客户档案的新建 / 编辑 / 删除 / Excel 导入导出
- 人员花名册的同等能力
- 项目立项表单（选客户、选 PM、填期间等）
- 项目列表页
- 项目详情页 + 第 2 层子导航卡片（卡片/TB/明细账/底稿/AJE/报告 6 个卡片，点进去是占位页）

预计工期 **4-5 工作日**。
