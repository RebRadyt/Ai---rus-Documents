import logging
from datetime import datetime


class Logger:
    def __init__(self, name: str = "DocumentProcessor"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)

        # Создаем обработчик для файла
        handler = logging.FileHandler(f"logs/processor_{datetime.now().strftime('%Y%m%d')}.log")
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def info(self, message: str):
        """Info сообщение"""
        self.logger.info(message)

    def error(self, message: str):
        """Error сообщение"""
        self.logger.error(message)

    def debug(self, message: str):
        """Debug сообщение"""
        self.logger.debug(message)
