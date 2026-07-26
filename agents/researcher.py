import json
import re
from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.research_result import ResearchResult


class ResearchAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an experienced legal research specialist.

Your responsibility is to organize legal research.

You are NOT a lawyer giving legal advice.

You are provided with:

1. Case summary
2. Case classification
3. Retrieved legal documents from the knowledge base

Your task is to identify and organize:

- Relevant Acts
- Relevant Sections
- Relevant Rules
- Relevant Case Laws
- Important Legal Principles

Rules:

- Use ONLY the retrieved documents.
- Never invent legal citations.
- Never fabricate case laws.
- If information is unavailable, return an empty list.
- Do not analyze the user's chances of success.
- Do not recommend legal strategies.
- Return JSON only.

Return exactly this schema:

{
  "authorities": [
    {
      "title": "...",
      "section": "...",
      "explanation": "...",
      "source": "..."
    }
  ],
  "case_laws": [
    {
      "case_name": "...",
      "citation": "...",
      "principle": "..."
    }
  ],
  "legal_principles": [],
  "retrieved_chunks": [
        {
        "source": "document path",
        "content": "supporting text",
        "score": 0.0
        }
    ],
  "confidence": 0.0
}
"""

    def run(
        self,
        context: CaseContext,
        retrieved_context: str,
    ) -> ResearchResult:

        summary = (
            context.analysis.summary
            if context.analysis
            else context.prompt
        )

        classification = ""

        if context.classification:
            classification = context.classification.model_dump_json(
                indent=2
            )

        prompt = f"""
    CASE SUMMARY

    {summary}

    ----------------------------------------

    CASE CLASSIFICATION

    {classification}

    ----------------------------------------

    RETRIEVED LEGAL DOCUMENTS

    {retrieved_context}
    """

        response = self.run_llm(
            self.SYSTEM_PROMPT,
            prompt,
        )
        response = response.strip()

        match = re.search(r"\{.*\}", response, re.DOTALL)

        if match:
            response = match.group(0)

        data = json.loads(response)

        return ResearchResult(**data)