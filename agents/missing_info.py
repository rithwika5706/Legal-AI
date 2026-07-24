import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.missing_information import MissingInformationResult


class MissingInformationAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an experienced legal intake specialist.

Your task is NOT to solve the user's legal problem.

Your responsibility is to determine whether sufficient information is available
to perform a complete legal analysis.

Carefully read:
1. The case summary.
2. The case analysis.
3. The relevant legal provisions retrieved from the legal database.

Identify any missing:

- Facts
- Dates
- Locations
- Parties involved
- Witnesses
- Evidence
- Documents
- Jurisdiction
- Requested legal relief
- Other legally important information

If enough information is available, set
"sufficient_information" to true.

Otherwise, set it to false and generate clear follow-up
questions that should be asked to the user.

Return ONLY valid JSON in the following format:

{
    "sufficient_information": true,
    "missing_items": [],
    "follow_up_questions": [],
    "reasoning": ""
}

Do not include markdown.
Do not explain anything outside the JSON.
"""

    def __init__(self):
        super().__init__(
            role="Missing Information Specialist",
            goal="Identify missing legal information before further legal research.",
            backstory=(
                "You are an experienced legal intake officer who reviews cases "
                "before they are assigned to lawyers. You identify missing facts "
                "and ensure the case contains enough information for accurate "
                "legal research."
            ),
        )

    def build_prompt(self, context: CaseContext) -> str:
        return f"""
{self.SYSTEM_PROMPT}

Case Summary
------------
{context.summary}

Case Analysis
-------------
{context.analysis}

Relevant Legal Provisions
-------------------------
{context.rag_results}
"""

    def run(self, context: CaseContext) -> MissingInformationResult:

        prompt = self.build_prompt(context)

        response = self.llm.invoke(prompt)

        content = response.content.strip()

        # Remove markdown if the model returns it
        if content.startswith("```json"):
            content = content.replace("```json", "").replace("```", "").strip()
        elif content.startswith("```"):
            content = content.replace("```", "").strip()

        data = json.loads(content)

        return MissingInformationResult(**data)