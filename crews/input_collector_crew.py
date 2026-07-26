import json
from pprint import pprint

from crewai import Crew, Process, Task

from agents.input_collector import InputCollectorAgent
from models.case_context import CaseContext
from models.input_collector_result import InputCollectorResult


class InputCollectorCrew:

    def __init__(self):
        self.agent = InputCollectorAgent()

    def run(
        self,
        prompt: str,
        documents: list,
        metadata: dict,
    ):

        documents_text = "\n\n".join(
            [
                doc.text
                for doc in documents
            ]
        )

        task = Task(

            description=f"""
You are the Input Collector Agent for a Legal AI system.

You are given:

---------------- USER PROMPT ----------------
{prompt}

---------------- EXTRACTED DOCUMENTS ----------------
{documents_text}

---------------- METADATA ----------------
{metadata}

Your responsibilities:

1. Understand the user's request.
2. Organize the extracted information.
3. Generate a concise factual summary.
4. Identify the legal domain ONLY if supported.
5. Detect unreadable or empty documents.
6. Never provide legal advice.
7. Never invent facts.

Return ONLY valid JSON.
""",

            expected_output="""
Return ONLY valid JSON in EXACTLY this format:

{
  "user_intent": "string",
  "initial_summary": "string",
  "legal_domain": "string or null",
  "warnings": [
    "string"
  ],
  "document_status": {
    "status": "ok | empty | partial | unreadable",
    "message": "Explanation of the document status"
  }
}

Do not include markdown.
Do not include ```json.
Do not add extra fields.
""",

            agent=self.agent.agent,
        )

        crew = Crew(
            agents=[self.agent.agent],
            tasks=[task],
            process=Process.sequential,
        )

        result = crew.kickoff()

        raw_output = str(result)

        print("\n========== RAW LLM OUTPUT ==========")
        print(raw_output)
        print("====================================\n")

        try:
            data = json.loads(raw_output)

        except json.JSONDecodeError as e:
            raise ValueError(
                f"LLM returned invalid JSON.\n\nOutput:\n{raw_output}"
            ) from e

        # ------------------------------
        # Normalize document_status
        # ------------------------------

        if "document_status" not in data:
            data["document_status"] = {}

        ds = data["document_status"]

        if not isinstance(ds, dict):
            ds = {"status": "unknown", "message": str(ds)}
            data["document_status"] = ds

        # Convert "reason" -> "message"
        if "reason" in ds and "message" not in ds:
            ds["message"] = ds.pop("reason")

        # Default values
        ds.setdefault("status", "unknown")
        ds.setdefault("message", "No document status provided.")

        # Remove unexpected keys
        allowed = {"status", "message"}
        data["document_status"] = {
            k: v for k, v in ds.items() if k in allowed
        }

        # Optional defaults
        data.setdefault("warnings", [])
        data.setdefault("legal_domain", None)

        print("\n========== NORMALIZED JSON ==========")
        pprint(data)
        print("=====================================\n")

        input_result = InputCollectorResult(**data)

        combined_text = "\n\n".join(
            [
                doc.text
                for doc in documents
            ]
        )

        context = CaseContext(
            prompt=prompt,
            documents=documents,
            combined_text=combined_text,
            metadata=metadata,
            input_result=input_result,
            rag_results=""
        )

        return context