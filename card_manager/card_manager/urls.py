from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Админка Django
    path('admin/', admin.site.urls),

    # Подключаем URLs из приложения cards
    path('cards/', include('cards.urls')),
]