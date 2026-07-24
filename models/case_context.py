from typing import Any

from pydantic import BaseModel, Field

from models.document import Document
from models.input_collector_result import InputCollectorResult


class CaseContext(BaseModel):
    # User Input
    prompt: str
    documents: list[Document]
    combined_text: str
    metadata: dict[str, Any]

    # Input Collector Output
    input_result: InputCollectorResult | None = None

    # Analyzer Output
    analysis: Any | None = None

    # Missing Information Output
    missing_information: Any | None = None

    # Research Output
    research: Any | None = None

    # Precedent Output
    precedents: Any | None = None

    # Draft Output
    draft: Any | None = None

    # Reviewer Output
    review: Any | None = None

    # Final Answer
    final_response: str | None = None

    rag_results: str
    missing_information: MissingInformationResult | None = None