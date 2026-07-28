import time

from models.execution_metrics import ExecutionMetrics

from crews.input_collector_crew import InputCollectorCrew
from crews.analyzer_crew import AnalyzerCrew
from crews.missing_info_crew import MissingInformationCrew
from crews.classifier_crew import ClassifierCrew
from crews.researcher_crew import ResearchCrew
from crews.precedent_crew import PrecedentCrew
from crews.legal_reasoning_crew import LegalReasoningCrew
from crews.draft_generator_crew import DraftGeneratorCrew
from crews.verification_crew import VerificationCrew


class LegalPipeline:

    @staticmethod
    def run(
        prompt,
        documents,
        metadata,
        history=None,
        progress_callback=None,
    ):

        metrics = []

        # -----------------------------------------
        # Input Collection
        # -----------------------------------------

        if progress_callback:
            progress_callback("Collecting Inputs...", 10)

        start = time.time()

        input_collector = InputCollectorCrew()

        context = input_collector.run(
            prompt=prompt,
            documents=documents,
            metadata=metadata,
        )

        metrics.append(
            ExecutionMetrics(
                agent="Input Collector",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Conversation History
        # -----------------------------------------

        if history:
            context.conversation_history = history

        # -----------------------------------------
        # Analyzer
        # -----------------------------------------

        if progress_callback:
            progress_callback("Analyzing Case...", 20)

        start = time.time()

        analyzer = AnalyzerCrew()
        context.analysis = analyzer.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Analyzer",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Missing Information
        # -----------------------------------------

        if progress_callback:
            progress_callback("Checking Missing Information...", 30)

        start = time.time()

        missing = MissingInformationCrew()
        context.missing_information = missing.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Missing Information",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Classification
        # -----------------------------------------

        if progress_callback:
            progress_callback("Classifying Legal Domain...", 40)

        start = time.time()

        classifier = ClassifierCrew()
        context.classification = classifier.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Classification",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Research
        # -----------------------------------------

        if progress_callback:
            progress_callback("Performing Legal Research...", 55)

        start = time.time()

        researcher = ResearchCrew()
        context.research_result = researcher.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Research",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Precedent
        # -----------------------------------------

        if progress_callback:
            progress_callback("Finding Relevant Precedents...", 70)

        start = time.time()

        precedent = PrecedentCrew()
        context.precedent_result = precedent.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Precedent",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Reasoning
        # -----------------------------------------

        if progress_callback:
            progress_callback("Generating Legal Reasoning...", 82)

        start = time.time()

        reasoning = LegalReasoningCrew()
        context.reasoning_result = reasoning.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Reasoning",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Draft Generation
        # -----------------------------------------

        if progress_callback:
            progress_callback("Generating Legal Draft...", 92)

        start = time.time()

        drafter = DraftGeneratorCrew()
        context.draft_result = drafter.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Draft",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Verification
        # -----------------------------------------

        if progress_callback:
            progress_callback("Verifying Final Response...", 100)

        start = time.time()

        verifier = VerificationCrew()
        context.verification_result = verifier.run(context)

        metrics.append(
            ExecutionMetrics(
                agent="Verification",
                duration=time.time() - start,
                success=True,
            )
        )

        # -----------------------------------------
        # Final Response
        # -----------------------------------------

        context.final_response = context.verification_result.final_answer

        # -----------------------------------------
        # Execution Metrics
        # -----------------------------------------

        context.execution_metrics = metrics

        return context