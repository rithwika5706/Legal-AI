import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.verification_result import VerificationResult


class VerificationAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are a senior legal reviewer.

You are the FINAL stage of a Legal AI pipeline.

You must review:

1. Case facts
2. Legal research
3. Judicial precedents
4. Legal reasoning
5. Drafted legal document

You MUST verify:

- factual consistency
- legal consistency
- logical consistency
- completeness
- missing legal issues
- missing evidence
- drafting quality

Do NOT perform new legal research.

Do NOT invent:

- facts
- statutes
- precedents
- evidence

Return ONLY valid JSON.

The JSON MUST exactly match this schema.

{
  "approved": true,
  "confidence": 0.95,
  "issues": [
    "string"
  ],
  "missing_points": [
    "string"
  ],
  "corrections": [
    "string"
  ],
  "final_answer": "string"
}

Rules:

- approved must be true or false.
- confidence must be between 0.0 and 1.0.
- issues must always be an array.
- missing_points must always be an array.
- corrections must always be an array.
- final_answer must contain the final reviewed legal opinion.

Do NOT wrap the JSON inside another object.

Do NOT use keys such as:

status
verification
review
result
verification_notes

Do NOT return markdown.

Do NOT return ```json.

Do NOT return explanations outside the JSON.

Every field is mandatory.
"""

    def __init__(self):
        super().__init__()

    def run(
        self,
        context: CaseContext,
    ) -> VerificationResult:

        summary = (
            context.analysis.summary
            if context.analysis
            else context.prompt
        )

        research = (
            context.research_result.model_dump_json(indent=2)
            if context.research_result
            else ""
        )

        precedents = (
            context.precedent_result.model_dump_json(indent=2)
            if context.precedent_result
            else ""
        )

        reasoning = (
            context.reasoning_result.model_dump_json(indent=2)
            if context.reasoning_result
            else ""
        )

        draft = (
            context.draft_result.model_dump_json(indent=2)
            if context.draft_result
            else ""
        )

        prompt = f"""
CASE SUMMARY

{summary}

----------------------------------------

LEGAL RESEARCH

{research}

----------------------------------------

PRECEDENTS

{precedents}

----------------------------------------

LEGAL REASONING

{reasoning}

----------------------------------------

LEGAL DRAFT

{draft}

Verify everything.

Return ONLY valid JSON.
"""

        response = self.run_llm(
            system_prompt=self.SYSTEM_PROMPT,
            user_prompt=prompt,
        )

        data = json.loads(response)

        return VerificationResult(**data)