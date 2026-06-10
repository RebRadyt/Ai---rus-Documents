import win32com.client as win32
from pathlib import Path


def create_word_document(template_path: str, output_path: str) -> None:
    """Создает новый Word документ на основе шаблона"""
    # Создаем директорию output/, если не существует
    Path("output/").mkdir(parents=True, exist_ok=True)

    # Преобразуем в абсолютный путь
    output_absolute = Path(output_path).resolve()

    word = win32.gencache.EnsureDispatch('Word.Application')
    word.Visible = False
    doc = word.Documents.Open(template_path)
    doc.SaveAs(str(output_absolute))
    doc.Close()
    word.Quit()


def update_word_document(doc_path: str, content_dict: dict) -> None:
    """Обновляет содержимое Word документа"""
    doc_absolute = Path(doc_path).resolve()

    word = win32.gencache.EnsureDispatch('Word.Application')
    word.Visible = False
    doc = word.Documents.Open(str(doc_absolute))

    for key, value in content_dict.items():
        # Поиск и замена заполнителей в документе
        find = doc.Range()
        find.Find.Execute(
            FindText=key,
            ReplaceWith=value,
            Replace=2  # wdReplaceAll
        )

    doc.Save()
    doc.Close()
    word.Quit()


def format_word_text(doc_path: str, range_start: int, range_end: int,
                     font_name: str = None, font_size: int = None,
                     bold: bool = False) -> None:
    """Форматирует текст в Word документе"""
    doc_absolute = Path(doc_path).resolve()

    word = win32.gencache.EnsureDispatch('Word.Application')
    word.Visible = False
    doc = word.Documents.Open(str(doc_absolute))

    range_obj = doc.Range(range_start, range_end)

    if font_name:
        range_obj.Font.Name = font_name
    if font_size:
        range_obj.Font.Size = font_size
    if bold:
        range_obj.Bold = 1

    doc.Save()
    doc.Close()
    word.Quit()