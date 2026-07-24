from pathlib import Path

from models.document import Document


class TXTLoader:

    @staticmethod
    def load(file_path: Path, upload_order: int):

        text = file_path.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        return [
            Document(
                filename=file_path.name,
                file_type=".txt",
                source="txt",
                page=1,
                upload_order=upload_order,
                text=text,
            )
        ]