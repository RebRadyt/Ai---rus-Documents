from src.infrastructure.template_manager import TemplateManager


class TemplateService:
    def __init__(self):
        self.template_manager = TemplateManager()

    def get_template_path(self, template_name: str) -> str:
        """Получает путь к шаблону"""
        return self.template_manager.get_template(template_name)

    def create_new_template(self, template_name: str, content: str) -> None:
        """Создает новый шаблон"""
        self.template_manager.create_template(template_name, content)

    def list_available_templates(self) -> list:
        """Список доступных шаблонов"""
        return self.template_manager.list_templates()
