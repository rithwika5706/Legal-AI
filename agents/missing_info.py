import json

from crewai import Crew, Process, Task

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

1. The case details.
2. The legal analysis.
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
questions.

Return ONLY valid JSON.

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

        super().__init__()

        self.agent = self.create_agent(

            role="Missing Information Specialist",

            goal="""
Identify missing legal information before legal research.

Determine whether enough information exists
for accurate legal analysis.
""",

            backstory="""
You are an experienced legal intake specialist.

You review legal cases before lawyers analyze them.
Your job is to identify missing facts, evidence,
documents, parties, dates, jurisdiction, and other
important legal details.
""",
        )


    def build_prompt(
        self,
        context: CaseContext,
    ) -> str:

        return f"""
{self.SYSTEM_PROMPT}

Case Details
------------

{context.combined_text}


Case Analysis
-------------

{context.analysis}


Relevant Legal Provisions
-------------------------

{context.rag_results}
"""


    def run(
        self,
        context: CaseContext,
    ) -> MissingInformationResult:

        prompt = self.build_prompt(context)


        task = Task(

            description=prompt,

            expected_output="""
Valid JSON containing:

sufficient_information,
missing_items,
follow_up_questions,
reasoning
""",

            agent=self.agent,
        )


        crew = Crew(

            agents=[
                self.agent
            ],

            tasks=[
                task
            ],

            process=Process.sequential,

            verbose=False,
        )


        result = crew.kickoff()


        content = str(result).strip()


        if content.startswith("```json"):

            content = (
                content
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

        elif content.startswith("```"):

            content = content.replace("```", "").strip()


        data = json.loads(content)


        output = MissingInformationResult(**data)


        context.missing_information = output


        return output