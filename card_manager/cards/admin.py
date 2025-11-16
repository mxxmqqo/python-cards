from django.contrib import admin
from .models import Card

@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    # Поля для отображения в списке карт в админке
    list_display = ('nominal', 'color', 'value')
    # Поля для фильтрации в админке
    list_filter = ('nominal', 'color')
    # Поля для поиска в админке
    search_fields = ('nominal', 'color')