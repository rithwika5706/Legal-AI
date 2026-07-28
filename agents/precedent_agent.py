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

IMPORTANT:
If the input documents are insufficient, DO NOT explain.
Return ONLY:

{
    "precedents": [],
    "overall_analysis": "Insufficient documents.",
    "confidence": 0.0
}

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
            "title": "",
            "citation": "",
            "court": "",
            "year": 0,
            "legal_principle": "",
            "relevance": "",
            "summary": "",
            "supports_client": false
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

        # -------------------------------
        # Clean LLM JSON response
        # -------------------------------

        response = response.strip()

        # Remove markdown JSON wrapper if present
        if response.startswith("```"):
            response = response.replace("```json", "")
            response = response.replace("```", "")
            response = response.strip()


        # -------------------------------
        # Safe JSON parsing
        # -------------------------------

        try:

            data = json.loads(response)

        except json.JSONDecodeError:

            print("\n========== PRECEDENT AGENT INVALID RESPONSE ==========")
            print(response)
            print("=======================================================\n")

            data = {
                "precedents": [],
                "overall_analysis": "No relevant precedents found.",
                "confidence": 0.0
            }

        # Safety layer
        data.setdefault("precedents", [])
        data.setdefault(
            "overall_analysis",
            "No relevant precedents found."
        )
        data.setdefault("confidence", 0.0)

        # Normalize each precedent
        for precedent in data["precedents"]:
            precedent.setdefault("title", "")
            precedent.setdefault("citation", "")
            precedent.setdefault("court", "")
            precedent.setdefault("legal_principle", "")
            precedent.setdefault("relevance", "")
            precedent.setdefault("summary", "")
            precedent.setdefault("supports_client", False)

            try:
                precedent["year"] = int(precedent.get("year", 0))
            except (ValueError, TypeError):
                precedent["year"] = 0

        return PrecedentResult(**data)