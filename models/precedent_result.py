from pydantic import BaseModel, Field
from models.precedent import CasePrecedent


class PrecedentResult(BaseModel):
    precedents: list[CasePrecedent] = Field(default_factory=list)
    overall_analysis: str
    confidence: float