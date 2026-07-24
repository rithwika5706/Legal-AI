from crewai import Crew, Process, Task

from agents.analyzer import AnalyzerAgent
from models.analysis_result import AnalysisResult


class AnalyzerCrew:

    def __init__(self):

        self.analyzer = AnalyzerAgent()

    def run(self, case_context):

        task = Task(

            description=f"""
Analyze the following legal case.

Case Information

{case_context.model_dump_json(indent=2)}

Identify:

- Parties involved
- Timeline
- Important facts
- Evidence
- Witnesses
- Locations
- Requested legal relief
- Legal domain
- Keywords

Summarize the case.

Return only structured output.
""",

            expected_output="""
A structured legal case analysis.
""",

            output_pydantic=AnalysisResult,

            agent=self.analyzer.agent
        )

        crew = Crew(

            agents=[self.analyzer.agent],

            tasks=[task],

            process=Process.sequential,

            verbose=True
        )

        result = crew.kickoff()

        return result.pydantic