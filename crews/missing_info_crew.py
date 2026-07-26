from agents.missing_info import MissingInformationAgent


class MissingInformationCrew:

    def __init__(self):
        self.agent = MissingInformationAgent()

    def run(self, context):
        return self.agent.run(context)