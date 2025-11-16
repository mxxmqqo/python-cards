from django.apps import AppConfig

class CardsConfig(AppConfig):
    # Уникальный идентификатор приложения
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cards'
    verbose_name = "Управление картами"