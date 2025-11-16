from django.urls import path
from . import views

# Определение URL паттернов для API карт
urlpatterns = [
    # API 1: Получение всех карт
    path('', views.get_all_cards, name='get_all_cards'),

    # API 2: Фильтрация карт (номинал ИЛИ цвет)
    path('filter/', views.filter_cards, name='filter_cards'),

    # API 3: Получение конкретной карты (номинал И цвет)
    path('<str:nominal>/<str:color>/', views.get_single_card, name='get_single_card'),

    # API 4: Создание новой карты
    path('create/', views.create_card, name='create_card'),

    # API 5: Обновление существующей карты
    path('update/<str:nominal>/<str:color>/', views.update_card, name='update_card'),

    # API 6: Удаление карты
    path('delete/<str:nominal>/<str:color>/', views.delete_card, name='delete_card'),
]