from pathlib import Path

from config import MAX_FILE_SIZE_MB


class Validator:

    @staticmethod
    def validate_prompt(prompt: str):

        if not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

    @staticmethod
    def validate_file(file_path: Path):

        if not file_path.exists():
            raise FileNotFoundError(file_path)

        size_mb = file_path.stat().st_size / (1024 * 1024)

        if size_mb > MAX_FILE_SIZE_MB:
            raise ValueError(
                f"{file_path.name} exceeds "
                f"{MAX_FILE_SIZE_MB} MB."
            )