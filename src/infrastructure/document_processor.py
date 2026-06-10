from docx import Document
from pathlib import Path


class DocumentProcessor:
    def __init__(self):
        pass

    def extract_text_from_docx(self, file_path: str) -> str:
        """Извлекает текст из DOCX файла"""
        doc = Document(file_path)
        full_text = []
        for paragraph in doc.paragraphs:
            full_text.append(paragraph.text)
        return '\n'.join(full_text)

    def create_document_from_template(self, template_path: str,
                                      output_path: str, replacements: dict) -> None:
        """Создает документ на основе шаблона с заменами"""
        doc = Document(template_path)

        for paragraph in doc.paragraphs:
            for key, value in replacements.items():
                if key in paragraph.text:
                    paragraph.text = paragraph.text.replace(key, value)

        doc.save(output_path)
