import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.verification_result import VerificationResult


class VerificationAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are a senior legal reviewer.

You are the FINAL stage of a Legal AI system.

Your job is to verify:

- Facts
- Legal reasoning
- Research
- Precedents
- Draft quality

Do NOT perform new legal research.

Never invent facts.

Return ONLY valid JSON matching the VerificationResult schema.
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
            context.reasoning.model_dump_json(indent=2)
            if context.reasoning
            else ""
        )

        draft = (
            context.draft.model_dump_json(indent=2)
            if context.draft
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