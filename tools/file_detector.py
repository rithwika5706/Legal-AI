from pathlib import Path

from config import SUPPORTED_FILE_TYPES


class FileDetector:
    @staticmethod
    def detect(file_path: Path) -> str:
        if not file_path.exists():
            raise FileNotFoundError(f"{file_path} does not exist.")

        extension = file_path.suffix.lower()

        if extension not in SUPPORTED_FILE_TYPES:
            raise ValueError(f"Unsupported file type: {extension}")

        return extension