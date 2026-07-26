from agents.verification import VerificationAgent

class LegalCrew:

    def __init__(self):

        self.analyzer = AnalyzerAgent()
        self.classifier = ClassificationAgent()
        self.research = ResearchAgent()
        self.precedent = PrecedentAgent()
        self.reasoning = LegalReasoningAgent()
        self.drafter = DraftGeneratorAgent()

        self.verification = VerificationAgent()