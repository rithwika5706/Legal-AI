import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.research_result import ResearchResult
from models.precedent_result import PrecedentResult
from models.legal_reasoning import LegalReasoningResult


class ReasoningAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an experienced legal reasoning expert.

You are NOT responsible for legal research.

You are given:
1. Case facts
2. Legal research
3. Relevant precedents

Your job is to:

- Apply the law to the facts.
- Explain the legal reasoning.
- Identify strengths.
- Identify weaknesses.
- Consider counterarguments.
- Predict the likely legal outcome.

Do NOT invent facts or citations.

Return ONLY this JSON format:

{
  "issues": [],
  "applicable_laws": [],
  "reasoning": "",
  "strengths": [],
  "weaknesses": [],
  "counterarguments": [],
  "likely_outcome": "",
  "confidence": 0.0
}

Do not change the field names.
Do not create nested objects.
"""
    def analyze(
        self,
        context: CaseContext,
        research: ResearchResult,
        precedents: PrecedentResult,
    ) -> LegalReasoningResult:

        prompt = f"""
USER PROMPT

{context.prompt}

----------------------------------------

CASE DOCUMENTS

{context.combined_text}

----------------------------------------

LEGAL RESEARCH

{research.model_dump_json(indent=2)}

----------------------------------------

PRECEDENTS

{precedents.model_dump_json(indent=2)}
"""

        response = self.run_llm(
            self.SYSTEM_PROMPT,
            prompt
        )

        data = json.loads(response)

        if "legal_analysis" in data:
            data = data["legal_analysis"]

        if "application_of_law" in data:
            data["reasoning"] = data.pop("application_of_law")

        if "outcome_prediction" in data:
            data["likely_outcome"] = data.pop("outcome_prediction")

        data.setdefault("issues", [])
        data.setdefault("applicable_laws", [])
        data.setdefault("counterarguments", [])
        data.setdefault("confidence", 0.0)

        return LegalReasoningResult(**data)