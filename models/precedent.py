from pydantic import BaseModel


class CasePrecedent(BaseModel):
    title: str
    citation: str
    court: str
    year: int

    legal_principle: str
    relevance: str
    summary: str

    supports_client: bool