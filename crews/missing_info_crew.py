from crewai import Crew, Task, Process

from agents.missing_info import MissingInformationAgent


class MissingInformationCrew:

    def __init__(self):
        self.agent = MissingInformationAgent()

    def run(self, context):

        task = Task(
            description="Identify missing legal information.",
            expected_output="JSON",
            agent=self.agent.agent
        )

        Crew(
            agents=[self.agent.agent],
            tasks=[task],
            process=Process.sequential
        ).kickoff()

        return self.agent.run(context)