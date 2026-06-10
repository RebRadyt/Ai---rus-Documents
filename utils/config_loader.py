import json
from pathlib import Path


class ConfigLoader:
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self) -> dict:
        """Загружает конфигурацию из файла"""
        if self.config_path.exists():
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Возвращаем стандартные настройки
            return {
                "output_dir": "output",
                "template_dir": "templates",
                "database_path": "data/database"
            }

    def get(self, key: str, default=None):
        """Получает значение из конфигурации"""
        return self.config.get(key, default)
