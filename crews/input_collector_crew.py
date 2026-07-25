import json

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

User Prompt:

{prompt}


Extracted Documents:

{documents_text}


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
A structured JSON object containing:

- user_intent
- initial_summary
- legal_domain
- warnings
- document_status
""",

            agent=self.agent.agent,
        )


        crew = Crew(

            agents=[
                self.agent.agent
            ],

            tasks=[
                task
            ],

            process=Process.sequential,
        )


        result = crew.kickoff()


        data = json.loads(str(result))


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