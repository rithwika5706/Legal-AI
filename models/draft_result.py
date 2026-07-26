from pydantic import BaseModel
from typing import List


class DraftSection(BaseModel):

    heading: str

    content: str


class DraftResult(BaseModel):

    title: str

    document: str

    sections: List[DraftSection]

    disclaimer: str