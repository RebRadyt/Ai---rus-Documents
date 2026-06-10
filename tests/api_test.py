import requests
import json
from typing import Dict, List, Optional


class OllamaClient:
    """
    Клиент для взаимодействия с локальным Ollama сервером
    """

    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api/chat"

    def chat(self,
             model: str,
             messages: List[Dict],
             stream: bool = False,
             options: Optional[Dict] = None) -> Dict:
        """
        Отправка запроса к Ollama API

        Args:
            model: Название модели (например, "qwen3-coder")
            messages: Список сообщений в формате [{"role": "user", "content": "текст"}]
            stream: Флаг стриминга
            options: Дополнительные опции

        Returns:
            Ответ от Ollama API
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
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Ошибка при запросе к Ollama: {str(e)}")

    def get_models(self) -> List[Dict]:
        """
        Получение списка доступных моделей
        """
        try:
            response = requests.get(f"{self.base_url}/api/tags")
            response.raise_for_status()
            return response.json().get("models", [])
        except requests.exceptions.RequestException as e:
            raise Exception(f"Ошибка при получении моделей: {str(e)}")

    def generate_response(self, model: str, prompt: str) -> str:
        """
        Генерация ответа по одному запросу

        Args:
            model: Название модели
            prompt: Текст запроса

        Returns:
            Ответ от модели
        """
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ]

        response = self.chat(model, messages)
        return response.get("message", {}).get("content", "")

    def chat_with_history(self, model: str, history: List[Dict]) -> str:
        """
        Чат с историей сообщений

        Args:
            model: Название модели
            history: Список сообщений [{"role": "user|assistant", "content": "текст"}]

        Returns:
            Ответ от модели
        """
        response = self.chat(model, history)
        return response.get("message", {}).get("content", "")


# Пример использования
if __name__ == "__main__":
    # Инициализация клиента
    client = OllamaClient()

    # Простой запрос
    try:
        response = client.chat(
            model="qwen3-coder",
            messages=[
                {
                    "role": "user",
                    "content": "Привет, как дела?"
                }
            ]
        )
        print("Ответ:", response.get("message", {}).get("content"))

        # Генерация ответа
        simple_response = client.generate_response(
            model="qwen3-coder",
            prompt="Объясни что такое искусственный интеллект"
        )
        print("Простой ответ:", simple_response)

        # Чат с историей
        history = [
            {"role": "user", "content": "Привет!"},
            {"role": "assistant", "content": "Привет! Как я могу помочь?"},
            {"role": "user", "content": "Расскажи о Python"}
        ]
        chat_response = client.chat_with_history("qwen3-coder", history)
        print("Ответ с историей:", chat_response)

    except Exception as e:
        print(f"Ошибка: {e}")
