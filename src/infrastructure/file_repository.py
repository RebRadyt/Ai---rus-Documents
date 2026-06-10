from pathlib import Path
import os


class FileRepository:
    def __init__(self, base_path: str):
        self.base_path = Path(base_path)

    def read_file(self, file_path: str) -> str:
        """Читает содержимое файла"""
        full_path = self.base_path / file_path
        with open(full_path, 'r', encoding='utf-8') as f:
            return f.read()

    def write_file(self, file_path: str, content: str) -> None:
        """Записывает содержимое в файл"""
        full_path = self.base_path / file_path
        os.makedirs(full_path.parent, exist_ok=True)
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)

    def list_files(self, directory: str) -> list:
        """Список файлов в директории"""
        dir_path = self.base_path / directory
        return [f.name for f in dir_path.iterdir() if f.is_file()]
