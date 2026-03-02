"""
Настройки для API тестов
"""
import os

# Базовый URL для тестирования
BASE_URL = "https://jsonplaceholder.typicode.com"

# Таймаут для запросов (в секундах)
TIMEOUT = 10

# Заголовки по умолчанию
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "User-Agent": "My-API-Tests/1.0"
}

# Коды ответов HTTP
HTTP_STATUS = {
    "OK": 200,
    "CREATED": 201,
    "NO_CONTENT": 204,
    "BAD_REQUEST": 400,
    "UNAUTHORIZED": 401,
    "FORBIDDEN": 403,
    "NOT_FOUND": 404,
    "SERVER_ERROR": 500
}