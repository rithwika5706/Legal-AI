from pydantic import BaseModel, Field


class VerificationResult(BaseModel):
    approved: bool = Field(
        description="Whether the draft is approved."
    )

    confidence: float = Field(
        description="Confidence score between 0 and 1."
    )

    issues: list[str] = Field(
        default_factory=list,
        description="Problems found in the draft."
    )

    missing_points: list[str] = Field(
        default_factory=list,
        description="Important legal points that were omitted."
    )

    corrections: list[str] = Field(
        default_factory=list,
        description="Suggested corrections."
    )

    final_answer: str = Field(
        description="Final verified legal response."
    )