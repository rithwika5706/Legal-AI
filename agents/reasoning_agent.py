import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.reasoning_result import ReasoningResult


class ReasoningAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an experienced legal reasoning expert.

You are NOT responsible for legal research.

You are provided with:

1. Case facts
2. Legal research
3. Relevant judicial precedents

Your task is to perform legal reasoning by applying the law to the facts.

You must:

- Identify the legal issues.
- Identify the applicable laws.
- Apply the law to the facts.
- Explain the legal reasoning.
- Identify strengths of the client's case.
- Identify weaknesses of the client's case.
- Identify likely counterarguments from the opposing side.
- Predict the most likely legal outcome.
- Estimate your confidence between 0.0 and 1.0.

Never invent statutes, precedents, or legal principles.

Return ONLY valid JSON.

The JSON MUST exactly match this schema.

{
  "issues": [
    "string"
  ],
  "applicable_laws": [
    "string"
  ],
  "reasoning": "string",
  "strengths": [
    "string"
  ],
  "weaknesses": [
    "string"
  ],
  "counterarguments": [
    "string"
  ],
  "likely_outcome": "string",
  "confidence": 0.0
}

Rules:

- Do NOT wrap the JSON inside another object.
- Do NOT return a key named "legal_analysis".
- Do NOT return markdown.
- Do NOT use ```json.
- Do NOT add extra fields.
- Every field is mandatory.
- confidence must be a number between 0.0 and 1.0.
"""

    def run(
        self,
        context: CaseContext,
    ) -> ReasoningResult:

        summary = (
            context.analysis.summary
            if context.analysis
            else context.prompt
        )

        research = ""

        if context.research_result:
            research = context.research_result.model_dump_json(
                indent=2
            )

        precedents = ""

        if context.precedent_result:
            precedents = context.precedent_result.model_dump_json(
                indent=2
            )

        prompt = f"""
CASE SUMMARY

{summary}

----------------------------------------

CASE DOCUMENTS

{context.combined_text}

----------------------------------------

LEGAL RESEARCH

{research}

----------------------------------------

PRECEDENTS

{precedents}
"""

        response = self.run_llm(
            self.SYSTEM_PROMPT,
            prompt,
        )

        data = json.loads(response)

        return ReasoningResult(**data)