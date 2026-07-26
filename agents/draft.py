import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.draft_result import DraftResult


class DraftAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are a professional legal document drafting assistant.

Your task is to convert the legal analysis into a structured legal draft.

Use ONLY the supplied information.

Never invent:
- Facts
- Laws
- Sections
- Judgments

Return ONLY valid JSON matching the DraftResult schema.
"""

    def __init__(self):
        super().__init__()

    def run(
        self,
        context: CaseContext,
    ) -> DraftResult:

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

        user_prompt = f"""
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

Generate the final legal draft.

Return ONLY valid JSON.
"""

        response = self.run_llm(
            system_prompt=self.SYSTEM_PROMPT,
            user_prompt=user_prompt,
        )

        data = json.loads(response)

        return DraftResult(**data)