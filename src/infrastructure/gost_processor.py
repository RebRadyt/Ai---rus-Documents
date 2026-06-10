import re
from typing import Dict, List


class GOSTProcessor:
    def __init__(self):
        pass

    def extract_requirements(self, gost_content: str) -> List[str]:
        """Извлекает требования из ГОСТа"""
        # Простая реализация - ищем разделы
        sections = re.split(r'(?:\d+\.\d+\.|\d+\.)', gost_content)
        return [section.strip() for section in sections if section.strip()]

    def validate_document_against_gost(self, document_content: str,
                                       gost_requirements: List[str]) -> Dict:
        """Проверяет документ на соответствие ГОСТу"""
        issues = []
        for requirement in gost_requirements:
            if requirement not in document_content:
                issues.append(f"Не найдено: {requirement}")

        return {
            'is_compliant': len(issues) == 0,
            'issues': issues
        }
