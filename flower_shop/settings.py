import os
from pathlib import Path
from urllib.parse import urlparse

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-secret-key")
DEBUG = os.getenv("DJANGO_DEBUG", "True").lower() == "true"
ALLOWED_HOSTS = [host.strip() for host in os.getenv("DJANGO_ALLOWED_HOSTS", "*").split(",")]
CORS_ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ALLOWED_ORIGINS",
        "http://localhost:3000,http://127.0.0.1:3000,http://localhost:3001,http://127.0.0.1:3001,http://localhost:5173,http://127.0.0.1:5173",
    ).split(",")
    if origin.strip()
]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "django_filters",
    "corsheaders",
    "drf_spectacular",
    "apps.accounts",
    "apps.catalog",
    "apps.orders",
    "apps.analytics",
    "apps.content",
    "apps.posiflora",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "flower_shop.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "flower_shop.wsgi.application"


def database_config():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        return {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }

    parsed = urlparse(database_url)
    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": parsed.path.lstrip("/"),
        "USER": parsed.username,
        "PASSWORD": parsed.password,
        "HOST": parsed.hostname,
        "PORT": parsed.port or 5432,
    }


DATABASES = {"default": database_config()}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "ru-ru"
TIME_ZONE = "Asia/Yekaterinburg"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ),
    "DEFAULT_FILTER_BACKENDS": (
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ),
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Flowers Shop API",
    "DESCRIPTION": "API для цветочного магазина: каталог, заявки, остатки, аналитика и JWT Bearer авторизация.",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
    "COMPONENT_SPLIT_REQUEST": True,
}

# --- Интеграция с Posiflora ---
# Домен клиента Posiflora, например: https://myshop.posiflora.com
POSIFLORA_DOMAIN = os.getenv("POSIFLORA_DOMAIN", "").strip()
# API-ключ, выданный администратором в панели Posiflora (заголовок X-Api-Key)
POSIFLORA_API_KEY = os.getenv("POSIFLORA_API_KEY", "").strip()
POSIFLORA_TIMEOUT = int(os.getenv("POSIFLORA_TIMEOUT", "30"))
POSIFLORA_MAX_RETRIES = int(os.getenv("POSIFLORA_MAX_RETRIES", "4"))
POSIFLORA_PAGE_SIZE = int(os.getenv("POSIFLORA_PAGE_SIZE", "300"))  # Posiflora: max 300
# Перезатягивать окно в часах при инкрементальной синхронизации (запас на расхождение часов)
POSIFLORA_SYNC_OVERLAP_HOURS = int(os.getenv("POSIFLORA_SYNC_OVERLAP_HOURS", "1"))
# Какие сущности синхронизировать (через запятую), по умолчанию — все
POSIFLORA_SYNC_ENTITIES = [
    entity.strip()
    for entity in os.getenv(
        "POSIFLORA_SYNC_ENTITIES",
        "stores,categories,bouquets,inventory_items,stock,orders,customers",
    ).split(",")
    if entity.strip()
]
# Автоматически создавать отсутствующие категории/точки при импорте товаров
POSIFLORA_CREATE_MISSING_REFS = os.getenv("POSIFLORA_CREATE_MISSING_REFS", "True").lower() == "true"
# Импортированные из Posiflora товары помечать как активные
POSIFLORA_PRODUCTS_ACTIVE = os.getenv("POSIFLORA_PRODUCTS_ACTIVE", "True").lower() == "true"
# Импортированные из Posiflora заказы/клиенты хранить как сырые записи (без маппинга в доменные модели)
POSIFLORA_MIRROR_ORDERS = os.getenv("POSIFLORA_MIRROR_ORDERS", "True").lower() == "true"

