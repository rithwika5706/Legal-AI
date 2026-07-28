from pydantic import BaseModel


class ExecutionPlan(BaseModel):
    run_analysis: bool = True
    run_missing_information: bool = True
    run_classification: bool = True
    run_research: bool = True
    run_precedent: bool = True
    run_reasoning: bool = True
    run_drafting: bool = True
    run_verification: bool = True

    explanation: str = ""