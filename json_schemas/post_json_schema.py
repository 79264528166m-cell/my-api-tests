"""
Схемы JSON для постов
"""

post_schema = {
    "type": "object",
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"}
    },
    "required": ["userId", "id", "title", "body"]
}

post_list_schema = {
    "type": "array",
    "items": post_schema
}

post_create_schema = {
    "type": "object",
    "properties": {
        "userId": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"}
    },
    "required": ["userId", "title", "body"]
}