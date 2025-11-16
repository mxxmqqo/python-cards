from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db.models import Q
import json
from .models import Card


@require_http_methods(["GET"])
def get_all_cards(request):
    """API 1: Получение всех карт из базы данных"""
    try:
        # Получаем все объекты Card из базы данных
        all_cards = Card.objects.all()
        # Преобразуем QuerySet в список словарей для JSON
        cards_data = [
            {
                "nominal": card.nominal,
                "color": card.color,
                "value": card.value
            }
            for card in all_cards
        ]
        # Возвращаем JSON ответ с данными всех карт
        return JsonResponse({"cards": cards_data}, status=200)
    except Exception as e:
        # Обработка ошибок с возвратом HTTP 500
        return HttpResponse(f"Ошибка сервера: {str(e)}", status=500)


@require_http_methods(["GET"])
def filter_cards(request):
    """API 2: Фильтрация карт по номиналу ИЛИ цвету / категории"""
    try:
        # Получаем параметры фильтрации из GET запроса
        nominal_filter = request.GET.get('nominal')
        color_filter = request.GET.get('color')

        # Начинаем с полного набора карт
        filtered_cards = Card.objects.all()

        if nominal_filter and color_filter:
            # Фильтрация по номиналу ИЛИ цвету
            filtered_cards = filtered_cards.filter(
                Q(nominal=nominal_filter) | Q(color=color_filter)
            )
        elif nominal_filter:
            # Фильтрация только по номиналу
            filtered_cards = filtered_cards.filter(nominal=nominal_filter)
        elif color_filter:
            # Фильтрация только по цвету
            filtered_cards = filtered_cards.filter(color=color_filter)

        # Преобразуем результат в список словарей
        cards_data = [
            {
                "nominal": card.nominal,
                "color": card.color,
                "value": card.value
            }
            for card in filtered_cards
        ]

        # Возвращаем отфильтрованные данные
        return JsonResponse({"filtered_cards": cards_data}, status=200)

    except Exception as e:
        # Обработка ошибок фильтрации
        return HttpResponse(f"Ошибка при фильтрации: {str(e)}", status=500)


@require_http_methods(["GET"])
def get_single_card(request, nominal, color):
    """API 3: Получение одной конкретной карты по номиналу И цвету"""
    try:
        # Ищем карту по уникальной комбинации номинала и цвета
        card = Card.objects.get(nominal=nominal, color=color)
        # Формируем данные найденной карты
        card_data = {
            "nominal": card.nominal,
            "color": card.color,
            "value": card.value
        }
        return JsonResponse({"card": card_data}, status=200)

    except Card.DoesNotExist:
        # Обработка случая, когда карта не найдена
        return HttpResponse("Карта не найдена", status=404)
    except Exception as e:
        # Общая обработка ошибок
        return HttpResponse(f"Ошибка сервера: {str(e)}", status=500)


@csrf_exempt
@require_http_methods(["POST"])
def create_card(request):
    """API 4: Создание новой карты"""
    try:
        # Парсим JSON данные из тела запроса
        data = json.loads(request.body)

        # Извлекаем параметры из запроса
        nominal = data.get('nominal')
        color = data.get('color')
        value = data.get('value')

        # Проверяем наличие всех обязательных полей
        if not all([nominal, color, value]):
            return HttpResponse("Отсутствуют обязательные поля", status=400)

        # Создаем новую карту в базе данных
        card = Card.objects.create(
            nominal=nominal,
            color=color,
            value=value
        )

        # Возвращаем сообщение об успешном создании
        return HttpResponse(f"Карта создана: {card.nominal} - {card.color}", status=201)

    except json.JSONDecodeError:
        # Обработка ошибки невалидного JSON
        return HttpResponse("Невалидный JSON", status=400)
    except Exception as e:
        # Общая обработка ошибок создания
        return HttpResponse(f"Ошибка при создании: {str(e)}", status=500)


@csrf_exempt
@require_http_methods(["PUT"])
def update_card(request, nominal, color):
    """API 5: Обновление существующей карты"""
    try:
        # Ищем карту для обновления
        card = Card.objects.get(nominal=nominal, color=color)
        # Парсим JSON данные запроса
        data = json.loads(request.body)

        # Обновляем поля карты (если они предоставлены в запросе)
        if 'nominal' in data:
            card.nominal = data['nominal']
        if 'color' in data:
            card.color = data['color']
        if 'value' in data:
            card.value = data['value']

        # Сохраняем изменения в базе данных
        card.save()

        return HttpResponse(f"Карта обновлена: {card.nominal} - {card.color}", status=200)

    except Card.DoesNotExist:
        return HttpResponse("Карта для обновления не найдена", status=404)
    except json.JSONDecodeError:
        return HttpResponse("Невалидный JSON", status=400)
    except Exception as e:
        return HttpResponse(f"Ошибка при обновлении: {str(e)}", status=500)


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_card(request, nominal, color):
    """API 6: Удаление карты из базы данных"""
    try:
        # Ищем карту для удаления
        card = Card.objects.get(nominal=nominal, color=color)
        # Удаляем карту из базы данных
        card.delete()

        return HttpResponse(f"Карта удалена: {nominal} - {color}", status=200)

    except Card.DoesNotExist:
        return HttpResponse("Карта для удаления не найдена", status=404)
    except Exception as e:
        return HttpResponse(f"Ошибка при удалении: {str(e)}", status=500)