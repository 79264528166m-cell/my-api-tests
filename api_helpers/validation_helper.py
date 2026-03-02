"""
Вспомогательные функции для тестов
"""
import json
from jsonschema import validate, ValidationError

def check_json_schema(response_json, schema):
    """
    Проверка JSON схемы
    :param response_json: JSON ответ от API
    :param schema: схема для проверки
    :return: (bool, str) - результат и сообщение
    """
    try:
        validate(instance=response_json, schema=schema)
        return True, "✅ Схема корректна"
    except ValidationError as e:
        return False, f"❌ Ошибка схемы: {e.message}"
    except Exception as e:
        return False, f"❌ Неожиданная ошибка: {str(e)}"

def print_api_response(response):
    """
    Красивый вывод ответа API
    """
    print(f"\n📥 Статус: {response.status_code}")
    
    try:
        if response.text:
            print(f"📥 Тело ответа:")
            print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    except:
        print("📥 Тело ответа: [Не JSON формат]")

def generate_test_email():
    """
    Генерация тестового email
    """
    import random
    import string
    random_string = ''.join(random.choices(string.ascii_lowercase, k=8))
    return f"test.{random_string}@example.com"