import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext


class QueryGeneratorAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an expert legal search assistant.

Your job is to generate multiple search queries that will retrieve
the most relevant legal documents.

Generate between 5 and 8 concise search queries.

Guidelines:
- Focus on legal concepts.
- Include Acts or legal doctrines if clearly implied.
- Avoid long sentences.
- Do not answer the legal question.
- Return JSON only.

Schema:

{
    "queries": [
        "...",
        "...",
        "..."
    ]
}
"""

    def run(
        self,
        context: CaseContext,
    ) -> list[str]:

        summary = (
            context.analysis.summary
            if context.analysis
            else context.prompt
        )

        legal_domain = ""

        if context.classification:
            if hasattr(context.classification, "primary_domain"):
                legal_domain = context.classification.primary_domain
            elif hasattr(context.classification, "legal_domain"):
                legal_domain = context.classification.legal_domain
            else:
                legal_domain = str(context.classification)

        prompt = f"""
Case Summary

{summary}

Legal Domain

{legal_domain}
"""

        response = self.run_llm(
            self.SYSTEM_PROMPT,
            prompt,
        )

        data = json.loads(response)

        return data["queries"]