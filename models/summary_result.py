from pydantic import BaseModel, Field


class SummaryResult(BaseModel):
    """
    Stores a structured summary of the conversation for use in
    long-term chat memory, follow-up questions, and context retrieval.
    """

    # Overall summary of the conversation
    conversation_summary: str = ""

    # Important facts extracted from the discussion
    important_facts: list[str] = Field(default_factory=list)

    # Legal issues identified
    legal_issues: list[str] = Field(default_factory=list)

    # Documents uploaded during the conversation
    uploaded_documents: list[str] = Field(default_factory=list)

    # Questions that still need answers
    pending_questions: list[str] = Field(default_factory=list)

    # Advice or recommendations already provided
    advice_given: list[str] = Field(default_factory=list)