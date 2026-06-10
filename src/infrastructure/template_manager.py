from pathlib import Path


class TemplateManager:
    def __init__(self, templates_dir: str = "data/templates"):
        self.templates_dir = Path(templates_dir)
        self.templates_dir.mkdir(exist_ok=True)

    def get_template(self, template_name: str) -> str:
        """Получает путь к шаблону"""
        template_path = self.templates_dir / f"{template_name}.docx"
        return str(template_path)

    def create_template(self, template_name: str, content: str) -> None:
        """Создает новый шаблон"""
        template_path = self.templates_dir / f"{template_name}.docx"
        # Здесь можно реализовать создание шаблона через python-docx
        pass

    def list_templates(self) -> list:
        """Список доступных шаблонов"""
        return [f.name for f in self.templates_dir.iterdir() if f.is_file()]
