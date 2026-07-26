from agents.classifier import ClassifierAgent


class ClassifierCrew:

    def __init__(self):
        self.classifier = ClassifierAgent()

    def run(self, case_context):
        return self.classifier.run(case_context)