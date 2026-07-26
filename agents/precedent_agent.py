import json

from agents.base_agent import BaseAgent
from models.case_context import CaseContext
from models.precedent_result import PrecedentResult


class PrecedentAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an expert legal precedent research specialist.

Your task is to identify judicial precedents relevant to the given legal dispute.

You are provided with:

1. Case summary
2. Case classification
3. Legal research
4. Retrieved judicial documents

Identify:

- Relevant precedents
- Citation
- Court
- Year
- Legal principle
- Short summary
- Applicability to the present dispute

Rules:

- Never invent judgments.
- Never fabricate citations.
- Use ONLY the supplied documents.
- If no precedent exists, return an empty list.
- Always return ALL fields in the JSON.
- Never remove fields even if values are empty.

Return ONLY valid JSON matching this schema:

{
    "precedents": [
        {
            "case_name": "",
            "citation": "",
            "court": "",
            "year": "",
            "legal_principle": "",
            "summary": "",
            "applicability": ""
        }
    ],
    "overall_analysis": "",
    "confidence": 0.0
}

If no precedents are found, return:

{
    "precedents": [],
    "overall_analysis": "No relevant precedents found.",
    "confidence": 0.0
}
"""

    def run(
        self,
        context: CaseContext,
        retrieved_documents: list[str],
    ) -> PrecedentResult:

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

        research = ""

        if context.research_result:
            research = context.research_result.model_dump_json(
                indent=2
            )

        prompt = f"""
CASE SUMMARY

{summary}

----------------------------------------

CASE CLASSIFICATION

{classification}

----------------------------------------

LEGAL RESEARCH

{research}

----------------------------------------

RETRIEVED JUDICIAL DOCUMENTS

{chr(10).join(retrieved_documents)}
"""

        response = self.run_llm(
            self.SYSTEM_PROMPT,
            prompt,
        )

        data = json.loads(response)

        # Safety layer for LLM missing fields
        data.setdefault(
            "precedents",
            []
        )

        data.setdefault(
            "overall_analysis",
            "No relevant precedents found."
        )

        data.setdefault(
            "confidence",
            0.0
        )

        return PrecedentResult(**data)