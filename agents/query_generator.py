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

        prompt = f"""
Case Summary:

{context.summary}

Case Classification:

{context.classification}
"""

        response = self.run_llm(
            self.SYSTEM_PROMPT,
            prompt
        )

        data = json.loads(response)
        
        return data["queries"]