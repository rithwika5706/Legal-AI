from pathlib import Path
import fitz

from models.document import Document


class PDFLoader:

    @staticmethod
    def load(file_path: Path, upload_order: int):

        documents = []

        pdf = fitz.open(file_path)

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text").strip()

            documents.append(
                Document(
                    filename=file_path.name,
                    file_type=".pdf",
                    source="pdf",
                    page=page_number,
                    upload_order=upload_order,
                    text=text,
                )
            )

        pdf.close()

        return documents