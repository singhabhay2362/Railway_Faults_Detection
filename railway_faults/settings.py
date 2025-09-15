import os
from pathlib import Path

# --------------------
# BASE SETTINGS
# --------------------
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-CHANGE_THIS_TO_A_SECRET_KEY"
DEBUG = True
ALLOWED_HOSTS = ["*"]  # change to your server IP/domain in production


# --------------------
# INSTALLED APPS
# --------------------
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party apps
    "rest_framework",       # DRF
    "corsheaders",          # For APIs (if accessed from frontend)

    # Local apps
    "faults",
]


# --------------------
# MIDDLEWARE
# --------------------
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",   # allow cross-origin
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# --------------------
# URLS & WSGI
# --------------------
ROOT_URLCONF = "railway_faults.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # global templates directory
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

WSGI_APPLICATION = "railway_faults.wsgi.application"
ASGI_APPLICATION = "railway_faults.asgi.application"


# --------------------
# DATABASE (MySQL)
# --------------------
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "railways_db",
        "USER": "root",
        "PASSWORD": "pass123",
        "HOST": "localhost",
        "PORT": "3306",
        "OPTIONS": {
            "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}


# --------------------
# PASSWORDS & AUTH
# --------------------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# --------------------
# INTERNATIONALIZATION
# --------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True


# --------------------
# STATIC & MEDIA
# --------------------
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "faults" / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "/fault_images/"
MEDIA_ROOT = BASE_DIR / "fault_images"


# --------------------
# DJANGO REST FRAMEWORK
# --------------------
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",  # for testing, change in prod
    ],
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
        "rest_framework.renderers.BrowsableAPIRenderer",
    ],
}


# --------------------
# CELERY CONFIG
# --------------------
CELERY_BROKER_URL = "redis://localhost:6379/0"       # needs Redis running
CELERY_RESULT_BACKEND = "redis://localhost:6379/0"
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_TIMEZONE = "Asia/Kolkata"


# --------------------
# WHATSAPP API CONFIG
# --------------------
WHATSAPP_API_URL = "https://graph.facebook.com/v18.0/YOUR_PHONE_NUMBER_ID/messages"  # replace with your phone number ID
WHATSAPP_ACCESS_TOKEN = "YOUR_WHATSAPP_TOKEN"  # replace with your token
WHATSAPP_DEFAULT_NUMBER = "+919690112362"      # replace with the serviceman's phone number in international format
SITE_URL = "http://127.0.0.1:8000"             # Base URL for constructing public image URLs


# --------------------
# CORS (if frontend/React connects)
# --------------------
CORS_ALLOW_ALL_ORIGINS = True


# --------------------
# DEFAULT PRIMARY KEY
# --------------------
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
