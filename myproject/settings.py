import os
from pathlib import Path

# 1. Loyihaning asosiy yo'li
BASE_DIR = Path(__file__).resolve().parent.parent

# 2. Xavfsizlik sozlamalari
SECRET_KEY = 'django-insecure-3@i#73i@_1c26ar77c%c#x@g^--hgf3+vy_)u3kizv^+xn17id'
DEBUG = True
ALLOWED_HOSTS = ['*']

# 3. Ilovalarni ro'yxatdan o'tkazish
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Sizning ilovangiz
    'myapp', 
]

# 4. Middleware (Xavfsizlik va boshqa xizmatlar)
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'myproject.urls'

# 5. Shablonlar (Frontend HTML fayllar yo'li)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.media',
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

# 6. Ma'lumotlar bazasi (SQLite)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 7. Parol tekshiruvi (Standart)
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# 8. Til va Vaqt (O'zbekiston uchun)
LANGUAGE_CODE = 'uz-uz'
TIME_ZONE = 'Asia/Tashkent'
USE_I18N = True
USE_TZ = True

# 9. Statik fayllar (CSS, JS)
STATIC_URL = 'static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# 10. Media fayllar (Kino posterlari va videolari)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# 11. Xavfsizlik va boshqa mayda sozlamalar
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# 12. Yuklash chegaralari (Katta videolar uchun foydali)
DATA_UPLOAD_MAX_MEMORY_SIZE = 524288000  # 500MB gacha ruxsat
FILE_UPLOAD_MAX_MEMORY_SIZE = 524288000