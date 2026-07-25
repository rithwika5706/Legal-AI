from crewai import Crew, Process, Task

from agents.classifier import ClassifierAgent
from models.classification_result import ClassificationResult


class ClassifierCrew:

    def __init__(self):

        self.classifier = ClassifierAgent()


    def run(self, case_context):

        task = Task(

            description=f"""
Classify the legal case.

Case Summary:

{case_context.analysis.summary}


Full Analysis:

{case_context.analysis.model_dump_json(indent=2)}


Determine:

- primary_area
- secondary_area
- matter_type
- case_category
- jurisdiction
- urgency
- confidence
""",

            expected_output="""
A structured legal classification result.
""",

            agent=self.classifier.agent,

            output_pydantic=ClassificationResult,
        )


        crew = Crew(

            agents=[
                self.classifier.agent
            ],

            tasks=[
                task
            ],

            process=Process.sequential,
        )


        result = crew.kickoff()

        return result.pydantic