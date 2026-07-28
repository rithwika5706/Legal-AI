from pydantic import BaseModel


class Citation(BaseModel):
    title: str = ""
    source: str = ""

    page: int | None = None
    section: str | None = None

    relevance: str = ""

    chunk_score: float | None = None