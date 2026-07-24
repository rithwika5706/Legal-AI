from pydantic import BaseModel
from typing import List


class MissingInformationResult(BaseModel):
    sufficient_information: bool
    missing_items: List[str]
    follow_up_questions: List[str]
    reasoning: str