import json

from crewai import Crew, Process, Task

from agents.input_collector import InputCollectorAgent
from models.case_context import CaseContext
from models.input_collector_result import InputCollectorResult


class InputCollectorCrew:

    def __init__(self):
        self.collector = InputCollectorAgent()

    def build_input_collector_task(
        self,
        prompt: str,
        extracted_text: str,
        metadata: dict,
    ) -> Task:

        return Task(
            description=f"""
You are the Input Collector Agent for a Legal AI system.

You are given:

User Prompt:
{prompt}

Extracted Documents:
{extracted_text}

Metadata:
{metadata}

Your responsibilities:

1. Understand the user's request.
2. Organize the extracted information.
3. Generate a concise factual summary.
4. Identify the likely legal domain ONLY if supported.
5. Detect unreadable or empty documents.
6. Never provide legal advice.
7. Never invent facts.

Return ONLY valid JSON.
""",
            expected_output="""
{
    "user_intent": "...",
    "initial_summary": "...",
    "legal_domain": "...",
    "warnings": [],
    "document_status": "valid"
}
""",
            agent=self.collector.agent,
        )

    def run(
        self,
        prompt: str,
        documents,
        extracted_text: str,
        metadata: dict,
    ) -> CaseContext:

        task = self.build_input_collector_task(
            prompt,
            extracted_text,
            metadata,
        )

        crew = Crew(
            agents=[self.collector.agent],
            tasks=[task],
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff()

        ai_result = InputCollectorResult.model_validate(
            json.loads(str(result))
        )

        context = CaseContext(
            prompt=prompt,
            documents=documents,
            combined_text=extracted_text,
            metadata=metadata,
            ai_result=ai_result,
        )

        return context