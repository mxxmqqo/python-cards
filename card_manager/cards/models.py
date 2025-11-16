from django.db import models


class Card(models.Model):
    # Поле для хранения номинала карты
    nominal = models.CharField(max_length=50, verbose_name="Номинал карты")

    # Поле для хранения цвета / категории карты
    color = models.CharField(max_length=50, verbose_name="Цвет/Категория карты")

    # Целочисленное значение карты для вычислений
    value = models.IntegerField(verbose_name="Числовое значение карты")

    class Meta:
        unique_together = ('nominal', 'color')
        verbose_name = "Карта"
        verbose_name_plural = "Карты"

    def __str__(self):
        # Строковое представление объекта для отладки и админки
        return f"{self.nominal} - {self.color} (значение: {self.value})"