from pathlib import Path

from tools.file_detector import FileDetector
from tools.pdf_loader import PDFLoader
from tools.docx_loader import DOCXLoader
from tools.txt_loader import TXTLoader
from tools.image_loader import ImageLoader


class FileLoader:

    @staticmethod
    def load(file_path: Path, upload_order: int):

        extension = FileDetector.detect(file_path)

        if extension == ".pdf":
            return PDFLoader.load(file_path, upload_order)

        elif extension == ".docx":
            return DOCXLoader.load(file_path, upload_order)

        elif extension == ".txt":
            return TXTLoader.load(file_path, upload_order)

        elif extension in [".png", ".jpg", ".jpeg"]:
            return ImageLoader.load(file_path, upload_order)

        raise ValueError(f"Unsupported file type: {extension}")