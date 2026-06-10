from src.infrastructure.gost_processor import GOSTProcessor
from src.infrastructure.file_repository import FileRepository


class GOSTService:
    def __init__(self):
        self.processor = GOSTProcessor()
        self.repository = FileRepository("data")

    def process_gost(self, gost_path: str) -> Dict:
        """Обрабатывает ГОСТ файл"""
        content = self.repository.read_file(gost_path)
        requirements = self.processor.extract_requirements(content)

        return {
            'path': gost_path,
            'requirements_count': len(requirements),
            'requirements': requirements
        }

    def validate_document_against_gosts(self, document_path: str,
                                        gost_paths: List[str]) -> Dict:
        """Проверяет документ по ГОСТам"""
        doc_content = self.repository.read_file(document_path)

        all_issues = []
        for gost_path in gost_paths:
            gost_data = self.process_gost(gost_path)
            validation_result = self.processor.validate_document_against_gost(
                doc_content, gost_data['requirements']
            )
            if not validation_result['is_compliant']:
                all_issues.extend(validation_result['issues'])

        return {
            'document': document_path,
            'compliant': len(all_issues) == 0,
            'issues': all_issues
        }
