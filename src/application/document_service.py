from src.infrastructure.document_processor import DocumentProcessor
from src.infrastructure.file_repository import FileRepository


class DocumentService:
    def __init__(self):
        self.processor = DocumentProcessor()
        self.repository = FileRepository("data")

    def process_document(self, input_path: str, output_path: str,
                         replacements: dict) -> str:
        """Обрабатывает документ с заменами"""
        # Извлекаем текст из входного файла
        content = self.repository.read_file(input_path)

        # Применяем замены (если нужно)
        processed_content = content
        for key, value in replacements.items():
            processed_content = processed_content.replace(key, value)

        # Записываем обработанный контент
        self.repository.write_file(output_path, processed_content)

        return output_path

    def merge_documents(self, input_paths: list, output_path: str) -> str:
        """Объединяет несколько документов"""
        merged_content = ""
        for path in input_paths:
            content = self.repository.read_file(path)
            merged_content += f"\n--- {path} ---\n{content}\n"

        self.repository.write_file(output_path, merged_content)
        return output_path
