from pydantic import BaseModel, Field


class LegalAuthority(BaseModel):
    title: str = ""
    section: str = ""
    explanation: str = ""
    source: str = ""


class CaseLaw(BaseModel):
    case_name: str = ""
    citation: str = ""
    principle: str = ""


class Citation(BaseModel):
    title: str = ""
    source: str = ""
    reference: str | None = None
    url: str | None = None


class RetrievedChunk(BaseModel):
    source: str = ""
    content: str = ""
    score: float = 0.0
    page: int | None = None
    section: str | None = None


class ResearchResult(BaseModel):
    authorities: list[LegalAuthority] = Field(default_factory=list)
    case_laws: list[CaseLaw] = Field(default_factory=list)
    legal_principles: list[str] = Field(default_factory=list)
    retrieved_chunks: list[RetrievedChunk] = Field(default_factory=list)
    citations: list[Citation] = Field(default_factory=list)
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)