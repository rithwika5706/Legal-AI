from typing import List

from pydantic import BaseModel


class LegalReasoningResult(BaseModel):
    """
    Final legal reasoning produced after combining
    case facts, legal research, and precedents.
    """

    issues: List[str]

    applicable_laws: List[str]

    reasoning: str

    strengths: List[str]

    weaknesses: List[str]

    counterarguments: List[str]

    likely_outcome: str

    confidence: float