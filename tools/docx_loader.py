from pathlib import Path

from docx import Document as DocxDocument

from models.document import Document


class DOCXLoader:

    @staticmethod
    def load(file_path: Path, upload_order: int):

        doc = DocxDocument(file_path)

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        return [
            Document(
                filename=file_path.name,
                file_type=".docx",
                source="docx",
                page=1,
                upload_order=upload_order,
                text=text,
            )
        ]