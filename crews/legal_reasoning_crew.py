from agents.reasoning_agent import ReasoningAgent


class LegalReasoningCrew:

    def __init__(self):
        self.agent = ReasoningAgent()

    def run(self, context):
        return self.agent.run(context)