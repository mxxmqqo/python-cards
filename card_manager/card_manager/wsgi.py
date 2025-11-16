import os
from django.core.wsgi import get_wsgi_application

# Указываем Django настройки проекта
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'card_manager.settings')

# Создаем WSGI приложение для развертывания
application = get_wsgi_application()