from agents.draft import DraftAgent


class DraftGeneratorCrew:

    def __init__(self):
        self.agent = DraftAgent()

    def run(self, context):
        return self.agent.run(context)