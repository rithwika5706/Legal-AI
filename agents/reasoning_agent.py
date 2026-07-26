import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.reasoning_result import ReasoningResult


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

Never invent laws or citations.

Return ONLY valid JSON.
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