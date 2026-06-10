import requests
import json
from typing import Dict, List, Optional
from src.config.settings import OLLAMA_BASE_URL


class OllamaClient:
    """
    Клиент для взаимодействия с локальным Ollama сервером
    """

    def __init__(self, base_url: str = OLLAMA_BASE_URL):
        self.base_url = base_url
        self.api_url = f"{base_url}/api/chat"

    def chat(self,
             model: str,
             messages: List[Dict],
             stream: bool = False,
             options: Optional[Dict] = None) -> Dict:
        """
        Отправка запроса к Ollama API
        """
        payload = {
            "model": model,
            "messages": messages,
            "stream": stream
        }

        if options:
            payload["options"] = options

        try:
            response = requests.post(
                self.api_url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=1800
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Ошибка при запросе к Ollama: {str(e)}")

    def generate_document_structure(self, content: str, document_type: str) -> str:
        """
        Генерация структуры документа с помощью AI
        """
        prompt = f"""
        Создай структуру документа типа '{document_type}' в соответствии с ГОСТ стандартами.
        Основной контент: {content}

        Включи следующие элементы:
        1. Оглавление
        2. Заголовки разделов
        3. Форматирование текста
        4. Списки и таблицы (если нужно)
        5. Стили для каждого элемента

        Ответ должен быть в формате, который можно использовать для создания Word документа.
        """

        messages = [
            {"role": "user", "content": prompt}
        ]

        response = self.chat("qwen3-coder", messages)
        return response.get("message", {}).get("content", "")

    def suggest_gost_compliance(self, content: str, gost_requirements: str) -> str:
        """
        Редактирует текст в соответствии с требованиями ГОСТ
        """
        prompt = f"""Редактируй следующий текст в соответствии с требованиями ГОСТ:

ГОСТ требования:
{gost_requirements}

Оригинальный текст:
{content}

Редактируй текст, чтобы он полностью соответствовал ГОСТ стандартам.
Включи:
1. Правильное форматирование
2. Соответствующую терминологию
3. Нужные заголовки и структуру
4. Списки и таблицы (если нужно)

Выведи ТОЛЬКО редактированный текст (без объяснений, без "Конечно"):

Редактированный текст:"""

        messages = [
            {"role": "user", "content": prompt}
        ]

        response = self.chat("qwen3-coder", messages)
        return response.get("message", {}).get("content", "")