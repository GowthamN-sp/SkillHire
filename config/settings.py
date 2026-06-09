# config/settings.py
# Add/update the following sections in your existing settings.py

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# ─────────────────────────────────────────────
# INSTALLED APPS — add the new apps
# ─────────────────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Your existing app
    'jobs',

    # New apps
    'accounts',           # Profile & user roles
    'notifications',      # Notification system
]

# ─────────────────────────────────────────────
# TEMPLATES — tell Django where global templates live
# ─────────────────────────────────────────────
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],   # ← Global templates folder
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'notifications.context_processors.notifications_count',
            ],
        },
    },
]

# ─────────────────────────────────────────────
# STATIC FILES
# ─────────────────────────────────────────────
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']   # Dev: your static/ folder
STATIC_ROOT = BASE_DIR / 'staticfiles'     # Prod: collected static

# ─────────────────────────────────────────────
# MEDIA FILES (uploaded images)
# ─────────────────────────────────────────────
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ─────────────────────────────────────────────
# AUTH REDIRECTS
# ─────────────────────────────────────────────
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

# ─────────────────────────────────────────────
# SIGNALS — needed for auto profile creation
# ─────────────────────────────────────────────
# This is handled in accounts/apps.py (explained in Step 5)