import argparse
from src.application.message_handler import MessageHandler


class CLIInterface:
    def __init__(self):
        self.message_handler = MessageHandler("data/database")

    def run(self):
        """Запуск через командную строку"""
        parser = argparse.ArgumentParser(description='Word Document Processor')
        parser.add_argument('--message', help='Сообщение для обработки')
        parser.add_argument('--template', help='Путь к шаблону')
        parser.add_argument('--gosts', nargs='+', help='Пути к ГОСТам')
        parser.add_argument('--output', help='Выходной файл')

        args = parser.parse_args()

        if not args.message:
            print("Ошибка: необходимо указать сообщение")
            return

        result = self.message_handler.process_message(
            args.message, 1, args.template or "", args.gosts or []
        )

        print(f"Обработано: {result['output_file']}")
