from pathlib import Path
from typing import Dict, List, Optional
import time
from src.infrastructure.word_processor import create_word_document, update_word_document
from src.infrastructure.database_manager import DatabaseManager
from src.infrastructure.ollama_client import OllamaClient


def read_file_safe(path: str) -> str:
    """Читает файл .txt или .docx и возвращает текст"""
    file_path = Path(path)

    if not file_path.exists():
        return ""

    suffix = file_path.suffix.lower()

    # Если это .docx файл, парсим с помощью python-docx
    if suffix == '.docx':
        try:
            from docx import Document
            doc = Document(str(file_path))
            text = " ".join([para.text for para in doc.paragraphs])
            return text.strip()
        except Exception as e:
            print(f"Ошибка парсинга .docx {path}: {e}")
            return ""

    # Если это .txt файл, читаем с разными кодировками
    encodings = ['utf-8', 'utf-16', 'cp1251', 'cp1252', 'latin-1']

    for encoding in encodings:
        try:
            return file_path.read_text(encoding=encoding)
        except (UnicodeDecodeError, UnicodeError):
            continue

    # Если ничего не подошло, читаем как binary
    try:
        return file_path.read_bytes().decode('utf-8', errors='ignore')
    except Exception:
        return ""


def chunk_text(text: str, max_chars: int = 10000) -> List[str]:
    """Разбивает текст на части по максимальному размеру"""
    chunks = []
    current_chunk = ""

    # Разбиваем текст по пробелам (не по строкам, чтобы не терять структуру)
    for word in text.split(" "):
        if len(current_chunk) + len(word) > max_chars:
            if current_chunk.strip():
                chunks.append(current_chunk.strip())
            current_chunk = ""
        current_chunk += word + " "

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    return chunks


def suggest_gost_with_retry(ollama_client: OllamaClient, message_content: str,
                            gost_content: str, max_retries: int = 3) -> Optional[str]:
    """Пытается отправить запрос к Ollama с retry"""
    for attempt in range(1, max_retries + 1):
        try:
            print(f"Попытка {attempt}/{max_retries} к Ollama...")
            result = ollama_client.suggest_gost_compliance(message_content, gost_content)
            print(f"Ollama успешно ответил: {result}")
            return result
        except Exception as e:
            if attempt == max_retries:
                print(f"Все попытки сложались. Ошибка: {e}")
                return None
            print(f"Попытка {attempt} сложилась: {e}. Retry через 5 секунд...")
            time.sleep(5)
    return None


def suggest_gost_with_chunks(ollama_client: OllamaClient, message_content: str,
                             gost_content: str, max_chars: int = 10000,
                             max_retries: int = 3) -> Optional[str]:
    """
    Разбивает большой текст на части (chunks) и отправляет несколько запросов к Ollama.
    Каждый chunk отправляется с retry.
    """
    chunks = chunk_text(gost_content, max_chars)

    if len(chunks) == 0:
        return None

    print(f"ГОСТ текст разбит на {len(chunks)} частей ({max_chars} символов каждая)")

    all_suggestions = []

    for i, chunk in enumerate(chunks):
        print(f"--- Chunk {i + 1}/{len(chunks)} ({len(chunk)} символов) ---")

        # Пытается отправить этот chunk с retry
        suggestion = suggest_gost_with_retry(
            ollama_client, message_content, chunk, max_retries=max_retries
        )

        if suggestion:
            all_suggestions.append(f"[Chunk {i + 1}]: {suggestion}")
        else:
            all_suggestions.append(f"[Chunk {i + 1}]: Ошибка - Ollama не ответил")

    # Соединяем все рекомендации
    final_result = "\n\n".join(all_suggestions)
    print(f"\nВсего получено {len(all_suggestions)} рекомендаций")

    return final_result


class MessageHandler:
    def __init__(self, db_path: str):
        self.db_manager = DatabaseManager(db_path)
        self.db_manager.create_tables()
        self.ollama_client = OllamaClient()

    def process_message(self, message_content: str, user_id: int,
                        template_path: str, gosts_paths: List[str]) -> Dict:
        """Обрабатывает сообщение пользователя"""
        message_id = self._generate_message_id()
        self.db_manager.save_message(message_id, message_content, user_id, 1)

        context = {
            'message': message_content,
            'template_path': template_path,
            'gosts_paths': gosts_paths,
            'user_id': user_id
        }

        output_path = f"output/output_{message_id}.docx"
        create_word_document(template_path, output_path)

        # Обновляем документ с учетом контекста
        update_word_document(output_path, {
            '[CONTENT]': message_content,
            '[TEMPLATE_PATH]': template_path,
            '[GOSTS_PATHS]': '; '.join(gosts_paths)
        })

        try:
            gost_texts = [read_file_safe(path) for path in gosts_paths if Path(path).exists()]
            gost_content = " ".join(gost_texts).strip()

            if gost_content:
                print(f"Общий размер ГОСТ текста: {len(gost_content)} символов")

                # Сокращаем сообщение если слишком длинное
                if len(message_content) > 2000:
                    print(f"Сообщение слишком длинное ({len(message_content)} символов), сокращаем до 2000")
                    message_content_short = message_content[:2000]
                else:
                    message_content_short = message_content

                compliance_suggestions = suggest_gost_with_chunks(
                    self.ollama_client, message_content_short, gost_content,
                    max_chars=999, max_retries=2
                )

                if compliance_suggestions:
                    print(f"\nРедактированный текст от Ollama:\n{compliance_suggestions}")
                    edited_text = compliance_suggestions.replace("Редактированный текст:", "").strip()

                    # === ФИКС: Создаём новый документ вместо update ===
                    edited_doc_path = f"output/edited_{message_id}.docx"

                    try:
                        from docx import Document

                        doc = Document(template_path)

                        for para in doc.paragraphs:
                            if '[CONTENT]' in para.text:
                                para.text = edited_text
                                break

                        doc.save(edited_doc_path)
                        print(f"✓ Создан новый документ: {edited_doc_path}")
                        output_path = edited_doc_path
                    except Exception as create_error:
                        print(f"Не удалось создать Word: {create_error}")
                        txt_path = f"output/edited_{message_id}.txt"
                        with open(txt_path, "w", encoding="utf-8") as f:
                            f.write(edited_text)
                        print(f"✓ Редактированный текст сохранён: {txt_path}")
                else:
                    print("Ollama не ответил после всех попыток")
            else:
                print("ГОСТ файлы пусты или не содержат текста")

        except Exception as e:
            print(f"Ошибка при использовании Ollama: {e}")

        return {
            'message_id': message_id,
            'output_file': output_path,
            'context': context
        }

    def _generate_message_id(self) -> str:
        """Генерирует уникальный идентификатор сообщения"""
        import uuid
        return str(uuid.uuid4())