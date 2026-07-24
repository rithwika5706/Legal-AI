from pathlib import Path
from typing import List

from pydantic import BaseModel


class CollectedInput(BaseModel):
    prompt: str
    uploaded_files: List[Path] = []