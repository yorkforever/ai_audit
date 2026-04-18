"""
AI Audit MVP - Django 配置
"""
from pathlib import Path
from decouple import config, Csv

# ============================================================
# 基础路径
# ============================================================
BASE_DIR = Path(__file__).resolve().parent.parent

# ============================================================
# 安全配置
# ============================================================
SECRET_KEY = config('SECRET_KEY', default='dev-key-change-in-prod')
DEBUG = config('DEBUG', default=True, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='127.0.0.1,localhost', cast=Csv())

# ============================================================
# 应用注册
# ============================================================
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

ROOT_URLCONF = 'ai_audit.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # 全局模板目录
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'ai_audit.wsgi.application'

# ============================================================
# 数据库（MVP 阶段用 SQLite）
# ============================================================
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ============================================================
# 密码校验（MVP 阶段简化，不做强制复杂度）
# ============================================================
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
]

# ============================================================
# 国际化
# ============================================================
LANGUAGE_CODE = 'zh-hans'  # 简体中文
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_TZ = True

# ============================================================
# 静态资源
# ============================================================
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'  # 部署时 collectstatic 收集到这里

# ============================================================
# 媒体文件（用户上传）
# ============================================================
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ============================================================
# 默认主键类型
# ============================================================
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ============================================================
# 日志配置
# ============================================================
LOGS_DIR = BASE_DIR / 'logs'
LOGS_DIR.mkdir(exist_ok=True)

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '[{asctime}] [{levelname}] [{name}] {message}',
            'style': '{',
        },
        'simple': {
            'format': '[{levelname}] {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'level': 'DEBUG' if DEBUG else 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'filename': LOGS_DIR / 'ai_audit.log',
            'when': 'midnight',
            'backupCount': 30,
            'encoding': 'utf-8',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

# ============================================================
# MVP 业务配置
# ============================================================
MVP_CONFIG = {
    'MAX_HEADER_SCAN_ROWS': 30,           # TB 解析时扫描前 N 行找表头
    'LEVENSHTEIN_THRESHOLD': 0.3,         # 映射记忆的相对编辑距离阈值
    'TEMPLATE_SLOT_PATTERN': r'\{\{([^}]+)\}\}',  # 槽位正则
}

# ============================================================
# 登录/登出配置
# ============================================================
LOGIN_URL = '/admin/login/'      # 未登录时跳转到 admin 登录（MVP 简化）
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'
