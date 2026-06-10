from tkinter import *
from tkinter import messagebox, filedialog
from src.application.message_handler import MessageHandler
import os
import win32com.client as win32


class GUIInterface:
    def __init__(self):
        self.root = Tk()
        self.root.title("Word Document Processor")
        self.root.geometry("600x400")

        # Инициализация обработчика сообщений
        self.message_handler = MessageHandler("data/database")

        # Сохраняем путь файла для кнопки открытия
        self.output_file_path = None

        # Элементы интерфейса
        self.setup_ui()

    def setup_ui(self):
        """Настройка пользовательского интерфейса"""
        # Поле ввода сообщения
        Label(self.root, text="Сообщение:").pack(pady=5)
        self.message_entry = Text(self.root, height=5, width=70)
        self.message_entry.pack(pady=5)

        # Кнопка выбора шаблона
        Button(self.root, text="Выбрать шаблон", command=self.select_template).pack(pady=5)
        self.template_label = Label(self.root, text="Шаблон: не выбран")
        self.template_label.pack(pady=5)

        # Кнопка выбора ГОСТов
        Button(self.root, text="Выбрать ГОСТы", command=self.select_gosts).pack(pady=5)
        self.gosts_label = Label(self.root, text="ГОСТы: не выбраны")
        self.gosts_label.pack(pady=5)

        # Кнопка отправки
        Button(self.root, text="Отправить", command=self.send_message).pack(pady=5)

        # Кнопка открыть файл
        Button(self.root, text="Открыть файл", command=self.open_file).pack(pady=5)
        self.output_file_label = Label(self.root, text="Файл: не создан")
        self.output_file_label.pack(pady=5)

        # Результаты
        self.result_text = Text(self.root, height=10, width=70)
        self.result_text.pack(pady=5)

    def select_template(self):
        """Выбор шаблона документа"""
        template_path = filedialog.askopenfilename(
            title="Выберите шаблон",
            filetypes=[("Word Documents", "*.docx"), ("All files", "*.*")]
        )
        if template_path:
            self.template_label.config(text=f"Шаблон: {template_path}")

    def select_gosts(self):
        """Выбор ГОСТов"""
        gosts_paths = filedialog.askopenfilenames(
            title="Выберите ГОСТы",
            filetypes=[("Word Documents", "*.docx"), ("All files", "*.*")]
        )
        if gosts_paths:
            self.gosts_label.config(text=f"ГОСТы: {', '.join(gosts_paths)}")

    def send_message(self):
        """Отправка сообщения"""
        message = self.message_entry.get("1.0", END).strip()
        template_path = self.template_label.cget("text").replace("Шаблон: ", "")
        gosts_paths = self.gosts_label.cget("text").replace("ГОСТы: ", "").split(", ")

        if not message:
            messagebox.showerror("Ошибка", "Введите сообщение")
            return

        # Очищаем пустые пути ГОСТов
        gosts_paths = [path.strip() for path in gosts_paths if path.strip()]

        try:
            result = self.message_handler.process_message(
                message, 1, template_path, gosts_paths
            )

            self.result_text.delete("1.0", END)
            self.result_text.insert("1.0", f"Сообщение обработано!\n"
                                           f"ID: {result['message_id']}\n"
                                           f"Файл: {result['output_file']}")

            # Сохраняем путь файла для кнопки открытия
            self.output_file_path = result['output_file']
            self.output_file_label.config(text=f"Файл: {result['output_file']}")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")

    def open_file(self):
        """Открытие созданного файла в Word"""
        if not self.output_file_path:
            messagebox.showwarning("Внимание", "Файл ещё не создан")
            return

        file_path = os.path.abspath(self.output_file_path)

        if not os.path.exists(file_path):
            messagebox.showerror("Ошибка", f"Файл не найден: {file_path}")
            return

        try:
            word = win32.gencache.EnsureDispatch('Word.Application')
            word.Visible = True
            word.Documents.Open(file_path)
        except Exception as e:
            messagebox.showerror("Ошибка Word", f"Не удалось открыть файл: {str(e)}")

    def run(self):
        """Запуск интерфейса"""
        self.root.mainloop()