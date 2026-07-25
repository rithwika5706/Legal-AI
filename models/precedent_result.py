from pydantic import BaseModel, Field


class CasePrecedent(BaseModel):
    title: str
    citation: str
    court: str
    year: int

    legal_principle: str
    relevance: str
    summary: str

    supports_client: bool


class PrecedentResult(BaseModel):
    precedents: list[CasePrecedent] = Field(default_factory=list)

    overall_analysis: str
    confidence: float