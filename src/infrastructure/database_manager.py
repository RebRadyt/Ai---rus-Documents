import os
from pathlib import Path


class DatabaseManager:
    def __init__(self, db_path: str):
        self.db_path = Path(db_path)
        self.messages_file = self.db_path / "messages.txt"
        self.users_file = self.db_path / "users.txt"
        self.chats_file = self.db_path / "chats.txt"

    def create_tables(self) -> None:
        """Создает файлы таблиц базы данных"""
        self.messages_file.parent.mkdir(parents=True, exist_ok=True)
        self.messages_file.touch()
        if not self.messages_file.exists():
            self.messages_file.touch()
        if not self.users_file.exists():
            self.users_file.touch()
        if not self.chats_file.exists():
            self.chats_file.touch()

    def save_message(self, message_id: str, content: str, user_id: int, chat_id: int) -> None:
        """Сохраняет сообщение в базу данных"""
        with open(self.messages_file, 'a', encoding='utf-8') as f:
            f.write(f"{message_id}::{content}::{user_id}::{chat_id}\n")

    def get_messages_by_chat(self, chat_id: int) -> list:
        """Получает сообщения по идентификатору чата"""
        messages = []
        with open(self.messages_file, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split('::')
                if len(parts) >= 4 and int(parts[3]) == chat_id:
                    messages.append({
                        'id': parts[0],
                        'content': parts[1],
                        'user_id': int(parts[2]),
                        'chat_id': int(parts[3])
                    })
        return messages

    def save_user(self, user_id: int, username: str) -> None:
        """Сохраняет пользователя в базу данных"""
        with open(self.users_file, 'a', encoding='utf-8') as f:
            f.write(f"{user_id}::{username}\n")

    def get_user(self, user_id: int) -> dict:
        """Получает пользователя по идентификатору"""
        with open(self.users_file, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split('::')
                if len(parts) >= 2 and int(parts[0]) == user_id:
                    return {'id': int(parts[0]), 'username': parts[1]}
        return None

    def save_chat(self, chat_id: int, user_id: int) -> None:
        """Сохраняет чат в базу данных"""
        with open(self.chats_file, 'a', encoding='utf-8') as f:
            f.write(f"{chat_id}::{user_id}\n")
