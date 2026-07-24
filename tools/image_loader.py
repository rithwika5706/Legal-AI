from pathlib import Path

from PIL import Image
import pytesseract

from models.document import Document


class ImageLoader:

    @staticmethod
    def load(file_path: Path, upload_order: int):

        image = Image.open(file_path)

        text = pytesseract.image_to_string(image)

        return [
            Document(
                filename=file_path.name,
                file_type=file_path.suffix.lower(),
                source="ocr",
                page=1,
                upload_order=upload_order,
                text=text.strip(),
            )
        ]