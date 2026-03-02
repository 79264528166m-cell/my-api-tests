"""
Клиент для работы с API
"""
import requests
import json
from project_config.settings import BASE_URL, TIMEOUT, HEADERS

class APIClient:
    """Класс для отправки запросов к API"""
    
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def get(self, endpoint, params=None):
        """
        GET запрос
        :param endpoint: endpoint (например: "users", "posts/1")
        :param params: параметры запроса (например: {"id": 1})
        """
        url = f"{self.base_url}/{endpoint}"
        print(f"\n🔵 GET запрос: {url}")
        if params:
            print(f"Параметры: {params}")
        
        response = self.session.get(url, params=params, timeout=TIMEOUT)
        print(f"🟢 Статус ответа: {response.status_code}")
        return response
    
    def post(self, endpoint, json_data=None):
        """
        POST запрос
        :param endpoint: endpoint
        :param json_data: данные в формате JSON
        """
        url = f"{self.base_url}/{endpoint}"
        print(f"\n🟠 POST запрос: {url}")
        if json_data:
            print(f"Данные: {json.dumps(json_data, indent=2, ensure_ascii=False)}")
        
        response = self.session.post(url, json=json_data, timeout=TIMEOUT)
        print(f"🟢 Статус ответа: {response.status_code}")
        return response
    
    def put(self, endpoint, json_data=None):
        """
        PUT запрос (полное обновление)
        """
        url = f"{self.base_url}/{endpoint}"
        print(f"\n🟡 PUT запрос: {url}")
        response = self.session.put(url, json=json_data, timeout=TIMEOUT)
        print(f"🟢 Статус ответа: {response.status_code}")
        return response
    
    def delete(self, endpoint):
        """
        DELETE запрос
        """
        url = f"{self.base_url}/{endpoint}"
        print(f"\n🔴 DELETE запрос: {url}")
        response = self.session.delete(url, timeout=TIMEOUT)
        print(f"🟢 Статус ответа: {response.status_code}")
        return response