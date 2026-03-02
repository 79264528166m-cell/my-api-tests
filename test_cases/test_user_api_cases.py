"""
Тесты для Users API
"""
import pytest
from api_helpers.api_client import APIClient
from api_helpers.validation_helper import check_json_schema, print_api_response
from json_schemas.user_json_schema import user_schema, user_list_schema
from project_config.settings import HTTP_STATUS

class TestUserAPI:
    """Класс с тестами для пользователей"""
    
    def setup_method(self):
        """Подготовка перед каждым тестом"""
        self.client = APIClient()
        print("\n" + "="*60)
        print(f"🔬 ЗАПУСК ТЕСТА")
        print("="*60)
    
    # ===== ПОЗИТИВНЫЕ ТЕСТЫ =====
    
    def test_get_all_users(self):
        """ТЕСТ 1: Получение списка всех пользователей"""
        print("\n📋 Тест: GET /users - получение всех пользователей")
        
        # Отправляем запрос
        response = self.client.get("users")
        print_api_response(response)
        
        # Проверяем статус код
        assert response.status_code == HTTP_STATUS["OK"], \
            f"Ожидался статус 200, получен {response.status_code}"
        
        # Получаем данные
        users = response.json()
        
        # Проверяем что список не пустой
        assert len(users) > 0, "Список пользователей пуст"
        print(f"✅ Получено пользователей: {len(users)}")
        
        # Проверяем схему
        is_valid, message = check_json_schema(users, user_list_schema)
        assert is_valid, message
        
        # Проверяем первого пользователя
        first_user = users[0]
        assert "id" in first_user, "У пользователя нет ID"
        assert "name" in first_user, "У пользователя нет имени"
        
        print("✅ Тест GET /users успешно пройден")
    
    def test_get_user_by_id(self):
        """ТЕСТ 2: Получение пользователя по ID"""
        print("\n📋 Тест: GET /users/1 - получение пользователя по ID")
        
        user_id = 1
        response = self.client.get(f"users/{user_id}")
        
        # Проверка статуса
        assert response.status_code == HTTP_STATUS["OK"]
        
        # Проверка данных
        user = response.json()
        assert user["id"] == user_id, f"ID пользователя должен быть {user_id}"
        assert "name" in user, "Отсутствует имя"
        assert "email" in user, "Отсутствует email"
        
        # Проверка схемы
        is_valid, message = check_json_schema(user, user_schema)
        assert is_valid, message
        
        print(f"✅ Найден пользователь: {user['name']} ({user['email']})")
    
    def test_create_user(self):
        """ТЕСТ 3: Создание нового пользователя"""
        print("\n📋 Тест: POST /users - создание пользователя")
        
        # Данные для создания
        new_user = {
            "name": "Иван Петров",
            "username": "ivan_petrov",
            "email": "ivan@example.com",
            "phone": "123-456-789",
            "website": "ivan.com"
        }
        
        response = self.client.post("users", json_data=new_user)
        print_api_response(response)
        
        # Проверка статуса (201 - Created)
        assert response.status_code == HTTP_STATUS["CREATED"], \
            f"Ожидался 201, получен {response.status_code}"
        
        # Проверка ответа
        created_user = response.json()
        assert "id" in created_user, "Не вернулся ID нового пользователя"
        assert created_user["name"] == new_user["name"], "Имя не совпадает"
        
        print(f"✅ Создан пользователь с ID: {created_user['id']}")
    
    # ===== НЕГАТИВНЫЕ ТЕСТЫ =====
    
    def test_get_nonexistent_user(self):
        """ТЕСТ 4: Получение несуществующего пользователя"""
        print("\n📋 Тест: GET /users/99999 - несуществующий пользователь")
        
        response = self.client.get("users/99999")
        
        # Должен вернуться 404 Not Found
        assert response.status_code == HTTP_STATUS["NOT_FOUND"], \
            f"Ожидался 404, получен {response.status_code}"
        
        print("✅ Корректно обработан запрос несуществующего пользователя")
    
    # ===== ПАРАМЕТРИЗОВАННЫЕ ТЕСТЫ =====
    
    @pytest.mark.parametrize("user_id,expected_name", [
        (1, "Leanne Graham"),
        (2, "Ervin Howell"),
        (3, "Clementine Bauch")
    ])
    def test_check_users_name(self, user_id, expected_name):
        """ТЕСТ 5: Проверка имен нескольких пользователей"""
        print(f"\n📋 Тест: Проверка пользователя ID={user_id}")
        
        response = self.client.get(f"users/{user_id}")
        assert response.status_code == HTTP_STATUS["OK"]
        
        user = response.json()
        assert user["name"] == expected_name, \
            f"Имя не совпадает. Ожидалось: {expected_name}, Получено: {user['name']}"
        
        print(f"✅ Пользователь {user_id} успешно проверен")