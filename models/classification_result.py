from pydantic import BaseModel


class ClassificationResult(BaseModel):
    primary_area: str
    secondary_area: str
    matter_type: str
    case_category: str
    jurisdiction: str
    urgency: str
    confidence: float