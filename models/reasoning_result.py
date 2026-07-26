from pydantic import BaseModel


class ReasoningResult(BaseModel):

    issues: list[str]

    applicable_laws: list[str]

    reasoning: str

    strengths: list[str]

    weaknesses: list[str]

    counterarguments: list[str]

    likely_outcome: str

    confidence: float