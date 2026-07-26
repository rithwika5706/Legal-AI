from crews.input_collector_crew import InputCollectorCrew
from crews.analyzer_crew import AnalyzerCrew
from crews.missing_information_crew import MissingInformationCrew
from crews.classifier_crew import ClassifierCrew
from crews.research_crew import ResearchCrew
from crews.precedent_crew import PrecedentCrew
from crews.legal_reasoning_crew import LegalReasoningCrew
from crews.draft_generator_crew import DraftGeneratorCrew
from crews.verification_crew import VerificationCrew


class LegalPipeline:

    def __init__(self):

        self.collector = InputCollectorCrew()
        self.analyzer = AnalyzerCrew()
        self.missing = MissingInformationCrew()
        self.classifier = ClassifierCrew()
        self.research = ResearchCrew()
        self.precedent = PrecedentCrew()
        self.reasoning = LegalReasoningCrew()
        self.drafter = DraftGeneratorCrew()
        self.verifier = VerificationCrew()

    def run(self, user_input, uploaded_docs):

        case_context = self.collector.run(
            user_input,
            uploaded_docs,
        )

        analysis = self.analyzer.run(case_context)

        missing = self.missing.run(case_context)

        classification = self.classifier.run(case_context)

        research = self.research.run(case_context)

        precedents = self.precedent.run(
            case_context,
            research,
        )

        reasoning = self.reasoning.run(
            case_context,
            research,
            precedents,
        )

        draft = self.drafter.run(
            case_context,
            reasoning,
        )

        verification = self.verifier.run(
            case_context,
            draft,
        )

        return verification