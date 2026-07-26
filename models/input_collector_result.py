from typing import List, Optional

from pydantic import BaseModel, Field


class DocumentStatus(BaseModel):
    status: str = Field(
        description="Overall document status such as ok, empty, partial, unreadable."
    )

    message: str = Field(
        description="Explanation of the document status."
    )


class InputCollectorResult(BaseModel):
    user_intent: str = Field(
        description="The user's primary objective."
    )

    initial_summary: str = Field(
        description="A concise factual summary of the user's prompt and uploaded documents."
    )

    legal_domain: Optional[str] = Field(
        default=None,
        description="Likely legal domain if it can be identified."
    )

    warnings: List[str] = Field(
        default_factory=list,
        description="Warnings such as unreadable or empty documents."
    )

    document_status: DocumentStatus = Field(
        description="Overall document processing status."
    )