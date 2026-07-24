from typing import List, Optional

from pydantic import BaseModel


class TimelineEvent(BaseModel):
    date: str
    event: str


class AnalysisResult(BaseModel):

    summary: str

    legal_domain: str

    parties: List[str]

    timeline: List[TimelineEvent]

    important_facts: List[str]

    evidence: List[str]

    witnesses: List[str]

    locations: List[str]

    requested_relief: Optional[str] = None

    keywords: List[str]

    confidence: float