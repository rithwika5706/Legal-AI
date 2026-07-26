import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.missing_information import MissingInformationResult


class MissingInformationAgent(BaseAgent):

    def __init__(self):
        super().__init__()


    SYSTEM_PROMPT = """
You are an experienced legal intake specialist.

Your task is NOT to solve the user's legal problem.

Your responsibility is to determine whether sufficient information
is available to perform a complete legal analysis.

Analyze:

1. Case details
2. Legal analysis
3. Relevant legal provisions

Identify missing:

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

If enough information exists:
"sufficient_information": true

Otherwise:
"sufficient_information": false

Return ONLY valid JSON.

Format:

{
    "sufficient_information": true,
    "missing_items": [],
    "follow_up_questions": [],
    "reasoning": ""
}

Do not use markdown.
Do not add explanations outside JSON.
"""


    def build_prompt(
        self,
        context: CaseContext,
    ) -> str:

        return f"""
{self.SYSTEM_PROMPT}


CASE DETAILS
============

{context.combined_text}


LEGAL ANALYSIS
==============

{context.analysis}


RELEVANT LEGAL INFORMATION
==========================

{context.rag_results}

"""


    def run(
        self,
        context: CaseContext,
    ) -> MissingInformationResult:


        prompt = self.build_prompt(context)


        response = self.run_llm(
            system_prompt=self.SYSTEM_PROMPT,
            user_prompt=prompt
        )


        content = response.strip()


        # Remove markdown if model adds it
        if content.startswith("```json"):

            content = (
                content
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

        elif content.startswith("```"):

            content = (
                content
                .replace("```", "")
                .strip()
            )


        try:

            data = json.loads(content)

        except json.JSONDecodeError:

            data = {
                "sufficient_information": False,
                "missing_items": [
                    "Unable to parse agent response"
                ],
                "follow_up_questions": [],
                "reasoning": content
            }


        result = MissingInformationResult(**data)


        context.missing_information = result


        return result