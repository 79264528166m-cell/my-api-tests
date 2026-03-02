"""
Тесты для Posts API
"""
import pytest
from api_helpers.api_client import APIClient
from api_helpers.validation_helper import check_json_schema, print_api_response
from json_schemas.post_json_schema import post_schema, post_list_schema
from project_config.settings import HTTP_STATUS

class TestPostAPI:
    """Тесты для работы с постами"""
    
    def setup_method(self):
        self.client = APIClient()
        print("\n" + "="*60)
    
    def test_get_all_posts(self):
        """ТЕСТ 1: Получение всех постов"""
        print("\n📋 Тест: GET /posts - все посты")
        
        response = self.client.get("posts")
        assert response.status_code == HTTP_STATUS["OK"]
        
        posts = response.json()
        assert len(posts) > 0, "Список постов пуст"
        
        # Проверка схемы
        is_valid, message = check_json_schema(posts, post_list_schema)
        assert is_valid, message
        
        print(f"✅ Получено постов: {len(posts)}")
    
    def test_get_posts_by_user(self):
        """ТЕСТ 2: Получение постов конкретного пользователя"""
        print("\n📋 Тест: GET /posts?userId=1 - посты пользователя")
        
        response = self.client.get("posts", params={"userId": 1})
        assert response.status_code == HTTP_STATUS["OK"]
        
        posts = response.json()
        assert len(posts) > 0, "У пользователя должны быть посты"
        
        # Все посты должны принадлежать userId=1
        for post in posts:
            assert post["userId"] == 1, f"Пост {post['id']} принадлежит другому пользователю"
        
        print(f"✅ Найдено {len(posts)} постов у пользователя 1")
    
    def test_create_post(self):
        """ТЕСТ 3: Создание нового поста"""
        print("\n📋 Тест: POST /posts - создание поста")
        
        new_post = {
            "title": "Мой первый пост",
            "body": "Это содержание моего первого поста",
            "userId": 1
        }
        
        response = self.client.post("posts", json_data=new_post)
        print_api_response(response)
        
        assert response.status_code == HTTP_STATUS["CREATED"]
        
        created_post = response.json()
        assert created_post["title"] == new_post["title"]
        assert "id" in created_post
        
        print(f"✅ Создан пост с ID: {created_post['id']}")
    
    def test_update_post(self):
        """ТЕСТ 4: Обновление существующего поста"""
        print("\n📋 Тест: PUT /posts/1 - обновление поста")
        
        updated_data = {
            "id": 1,
            "title": "Обновленный заголовок",
            "body": "Обновленное содержание",
            "userId": 1
        }
        
        response = self.client.put("posts/1", json_data=updated_data)
        assert response.status_code == HTTP_STATUS["OK"]
        
        updated_post = response.json()
        assert updated_post["title"] == "Обновленный заголовок"
        
        print("✅ Пост успешно обновлен")
    
    def test_delete_post(self):
        """ТЕСТ 5: Удаление поста"""
        print("\n📋 Тест: DELETE /posts/1 - удаление поста")
        
        response = self.client.delete("posts/1")
        assert response.status_code == HTTP_STATUS["OK"]
        
        print("✅ Пост успешно удален")
    
    def test_get_nonexistent_post(self):
        """ТЕСТ 6: Получение несуществующего поста"""
        print("\n📋 Тест: GET /posts/99999 - несуществующий пост")
        
        response = self.client.get("posts/99999")
        assert response.status_code == HTTP_STATUS["NOT_FOUND"]
        
        print("✅ Корректная обработка 404")