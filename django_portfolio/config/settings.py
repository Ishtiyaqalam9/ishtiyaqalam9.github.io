"""Settings for the Django portfolio.

Local development works with zero configuration (SQLite + local media uploads).
On Vercel, set DATABASE_URL (Postgres) and CLOUDINARY_URL (uploaded media),
plus DJANGO_SECRET_KEY / DJANGO_ALLOWED_HOSTS / DJANGO_DEBUG=0.
"""
import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
ON_VERCEL = bool(
    os.environ.get("VERCEL")
    or os.environ.get("VERCEL_ENV")
    or os.environ.get("AWS_LAMBDA_FUNCTION_NAME")
)


def env_flag(name: str, default: bool = False) -> bool:
    return os.environ.get(name, str(int(default))).strip().lower() in {
        "1", "true", "yes", "on"
    }


SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "").strip()
if ON_VERCEL and len(SECRET_KEY) < 50:
    raise ImproperlyConfigured(
        "DJANGO_SECRET_KEY must be set to a long random value on Vercel. "
        "Generate one with: python -c \"import secrets; print(secrets.token_urlsafe(50))\""
    )
if not SECRET_KEY:
    SECRET_KEY = "local-development-only-change-this-before-deploying"

DEBUG = False if ON_VERCEL else env_flag("DJANGO_DEBUG", default=True)

_default_hosts = ["localhost", "127.0.0.1", "[::1]", ".vercel.app"]
ALLOWED_HOSTS = list(
    dict.fromkeys(
        _default_hosts
        + [
            host.strip()
            for host in os.environ.get("DJANGO_ALLOWED_HOSTS", "").split(",")
            if host.strip()
        ]
    )
)
CSRF_TRUSTED_ORIGINS = [
    "https://*.vercel.app",
    *[
        origin.strip()
        for origin in os.environ.get("DJANGO_CSRF_ORIGINS", "").split(",")
        if origin.strip()
    ],
]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "portfolio",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# Different Vercel Postgres/Neon integrations use different variable names.
DATABASE_URL = (
    os.environ.get("POSTGRES_URL_NON_POOLING")
    or os.environ.get("DATABASE_URL_UNPOOLED")
    or os.environ.get("DATABASE_URL")
    or os.environ.get("POSTGRES_URL")
    or os.environ.get("POSTGRES_PRISMA_URL")
    or os.environ.get("NEON_DATABASE_URL")
    or ""
).strip()

if ON_VERCEL and not DATABASE_URL:
    raise ImproperlyConfigured(
        "No Postgres database URL found. On Vercel, add a Postgres database "
        "(Vercel Storage/Neon/Supabase) and set DATABASE_URL (or POSTGRES_URL). "
        "SQLite cannot be used on Vercel because the filesystem is read-only."
    )

if DATABASE_URL:
    DATABASES = {
        "default": dj_database_url.parse(
            DATABASE_URL,
            conn_max_age=600,
            ssl_require=ON_VERCEL,
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Dhaka"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
        "LOCATION": MEDIA_ROOT,
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

# Uploads cannot be written to Vercel's read-only filesystem. When
# CLOUDINARY_URL is set, all ImageField/FileField uploads go to Cloudinary.
if os.environ.get("CLOUDINARY_URL"):
    STORAGES["default"] = {"BACKEND": "config.storage.CloudinaryMediaStorage"}

# Serve static files straight from the app/static dirs, so the site also works
# with DEBUG=0 before collectstatic has run (Vercel still runs collectstatic).
WHITENOISE_USE_FINDERS = True
WHITENOISE_AUTOREFRESH = DEBUG

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = ON_VERCEL or env_flag("DJANGO_SSL_REDIRECT")
SECURE_HSTS_SECONDS = int(
    os.environ.get("DJANGO_HSTS_SECONDS", "31536000" if ON_VERCEL else "0")
)
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
X_FRAME_OPTIONS = os.environ.get("DJANGO_X_FRAME_OPTIONS", "DENY")
