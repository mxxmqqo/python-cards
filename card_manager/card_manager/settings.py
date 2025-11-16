import os
from pathlib import Path

# Указываем базовую директорию проекта
BASE_DIR = Path(__file__).resolve().parent.parent

# Секретный ключ для безопасности
SECRET_KEY = 'django-insecure-your-secret-key-here'

# Режим отладки - ВКЛ для разработки
DEBUG = True

# Разрешенные хосты (для локальной разработки)
ALLOWED_HOSTS = []

# Подключаемые приложения
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'cards', # Наше приложение для работы с картами
]

# Промежуточное ПО для обработки запросов
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Корневой URL configuration
ROOT_URLCONF = 'card_manager.urls'

# Настройки шаблонов
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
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

# WSGI приложение для развертывания
WSGI_APPLICATION = 'card_manager.wsgi.application'

# Настройки базы данных (используем SQLite по умолчанию)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Валидация паролей
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Язык и временная зона
LANGUAGE_CODE = 'ru-ru' # Русский язык
TIME_ZONE = 'Europe/Moscow' # Московское время
USE_I18N = True # Включена интернационализация (переводы)
USE_TZ = True # Использование часовых поясов

# Статические файлы
STATIC_URL = 'static/'

# Тип поля для первичных ключей по умолчанию
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'