from pydantic import BaseModel, Field


class LegalAuthority(BaseModel):
    title: str
    section: str
    explanation: str
    source: str


class CaseLaw(BaseModel):
    case_name: str
    citation: str
    principle: str


class RetrievedChunk(BaseModel):
    source: str
    content: str
    score: float


class ResearchResult(BaseModel):
    authorities: list[LegalAuthority] = Field(default_factory=list)
    case_laws: list[CaseLaw] = Field(default_factory=list)
    legal_principles: list[str] = Field(default_factory=list)
    retrieved_chunks: list[RetrievedChunk] = Field(default_factory=list)
    confidence: float = 0.0