from agents.verification import VerificationAgent


class VerificationCrew:

    def __init__(self):
        self.agent = VerificationAgent()

    def run(self, context):
        return self.agent.run(context)