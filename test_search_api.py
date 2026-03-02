"""
Тест для поиска
"""
import pytest
from api_helpers.api_client import APIClient

class TestSearchAPI:
    """Тесты для поиска"""
    
    def setup_method(self):
        """Подготовка перед каждым тестом"""
        self.client = APIClient()
        print("\n" + "="*50)
    
    def test_search(self):
        """Тест поиска"""
        print("\n📋 Проверка поиска по слову 'python'")
        
        # Отправляем запрос на поиск
        response = self.client.get("https://api.weatherapi.com/v1")
        
        # Проверяем что запрос успешный
        assert response.status_code == 200, f"Ошибка: {response.status_code}"
        
        # Получаем данные
        data = response.json()
        
        # Проверяем что есть результаты
        assert "results" in data, "В ответе нет поля 'results'"
        assert len(data["results"]) > 0, "Поиск не дал результатов"
        
        print(f"✅ Найдено результатов: {len(data['results'])}")
        print(f"Первый результат: {data['results'][0]}")