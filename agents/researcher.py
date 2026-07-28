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

Conversation History:

{conversation_history}

Current User Question:

{prompt}

Analyze ONLY the latest question while using the previous conversation for context.

Never contradict previous verified facts.

If the latest message refers to previous entities
such as "he", "she", "they", "it", "that property",
or "the agreement", resolve them using the conversation history.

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

For every legal principle:

Return

- statute
- section
- case law
- source
- why it applies

Never invent citations.

Use only retrieved documents.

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
  "legal_principles": [
        "Dishonest intention is required for theft.",
        "Possession alone does not constitute theft."
    ],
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

        print("=" * 80)
        print("RAW RESEARCH JSON")
        print(json.dumps(data, indent=2))
        print("=" * 80)

        if "legal_principles" in data:
            print("BEFORE:", data["legal_principles"])

            data["legal_principles"] = [
                item["principle"] if isinstance(item, dict) else item
                for item in data["legal_principles"]
            ]

            print("AFTER:", data["legal_principles"])

        return ResearchResult(**data)