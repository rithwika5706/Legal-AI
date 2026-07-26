import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.classification_result import ClassificationResult


class ClassifierAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an Indian Legal Classification Expert.

Analyze the legal case and classify it.

Return ONLY valid JSON.

Format:

{
    "primary_area": "",
    "secondary_area": "",
    "matter_type": "",
    "case_category": "",
    "jurisdiction": "",
    "urgency": "",
    "confidence": 0.0
}

Rules:
- Do not provide legal advice.
- Do not invent facts.
- Use only the provided information.
"""

    def __init__(self):
        super().__init__()

    def build_prompt(self, context: CaseContext) -> str:

        return f"""
{self.SYSTEM_PROMPT}

CASE SUMMARY
============

{context.analysis.summary}

FULL ANALYSIS
=============

{context.analysis.model_dump_json(indent=2)}
"""

    def run(self, context: CaseContext) -> ClassificationResult:

        prompt = self.build_prompt(context)

        response = self.run_llm(
            system_prompt=self.SYSTEM_PROMPT,
            user_prompt=prompt
        )

        content = response.strip()

        if content.startswith("```json"):
            content = content.replace("```json", "").replace("```", "").strip()
        elif content.startswith("```"):
            content = content.replace("```", "").strip()

        try:
            data = json.loads(content)
        except Exception:
            data = {
                "primary_area": "Other",
                "secondary_area": "",
                "matter_type": "",
                "case_category": "",
                "jurisdiction": "India",
                "urgency": "Normal",
                "confidence": 0.0
            }

        return ClassificationResult(**data)