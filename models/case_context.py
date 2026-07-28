from typing import Any

from pydantic import BaseModel, Field

from models.document import Document
from models.execution_metrics import ExecutionMetrics
from models.input_collector_result import InputCollectorResult
from models.analysis_result import AnalysisResult
from models.missing_information import MissingInformationResult
from models.classification_result import ClassificationResult
from models.research_result import ResearchResult
from models.precedent_result import PrecedentResult
from models.reasoning_result import ReasoningResult
from models.draft_result import DraftResult
from models.verification_result import VerificationResult


class CaseContext(BaseModel):

    # -----------------------------------------------------
    # User Input
    # -----------------------------------------------------

    prompt: str = ""

    documents: list[Document] = Field(default_factory=list)

    conversation_history: list = Field(default_factory=list)

    conversation_summary: str = ""

    combined_text: str = ""

    metadata: dict[str, Any] = Field(default_factory=dict)

    execution_metrics: list[ExecutionMetrics] = Field(default_factory=list)

    # -----------------------------------------------------
    # Pipeline Outputs
    # -----------------------------------------------------

    input_result: InputCollectorResult | None = None

    analysis: AnalysisResult | None = None

    missing_information: MissingInformationResult | None = None

    classification: ClassificationResult | None = None

    research_result: ResearchResult | None = None

    precedent_result: PrecedentResult | None = None

    reasoning_result: ReasoningResult | None = None

    draft_result: DraftResult | None = None

    verification_result: VerificationResult | None = None

    # -----------------------------------------------------
    # RAG
    # -----------------------------------------------------

    rag_results: str = ""

    # Optional future use
    retrieved_chunks: list = Field(default_factory=list)

    citations: list = Field(default_factory=list)

    # -----------------------------------------------------
    # Final Output
    # -----------------------------------------------------

    final_response: str = ""

    model_config = {
        "arbitrary_types_allowed": True
    }