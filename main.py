from crews.input_collector_crew import InputCollectorCrew
from crews.analyzer_crew import AnalyzerCrew
from crews.missing_information_crew import MissingInformationCrew
from crews.classifier_crew import ClassifierCrew
from crews.research_crew import ResearchCrew
from crews.precedent_crew import PrecedentCrew


def main():

    prompt = (
        "My landlord did not return my security deposit."
    )

    files = [
        "data/lease.pdf",
        "data/chat.png",
    ]

    # ----------------------------
    # Input Collection
    # ----------------------------
    input_collector = InputCollectorCrew()

    context = input_collector.run(
        prompt=prompt,
        files=files,
    )

    # ----------------------------
    # Analysis
    # ----------------------------
    analyzer = AnalyzerCrew()
    context.analysis = analyzer.run(context)

    # ----------------------------
    # Missing Information
    # ----------------------------
    missing_info = MissingInformationCrew()
    context.missing_information = missing_info.run(context)

    # ----------------------------
    # Classification
    # ----------------------------
    classifier = ClassifierCrew()
    context.classification = classifier.run(context)

    # ----------------------------
    # Research
    # ----------------------------
    researcher = ResearchCrew()
    context.research_result = researcher.run(context)

    # ----------------------------
    # Precedents
    # ----------------------------
    precedent = PrecedentCrew()
    context.precedent_result = precedent.run(context)

    # ==================================================
    # OUTPUT
    # ==================================================

    print("=" * 80)
    print("CASE SUMMARY")
    print("=" * 80)
    print(context.case_summary)

    print("\n" + "=" * 80)
    print("LEGAL ISSUES")
    print("=" * 80)
    for issue in context.legal_issues:
        print(f"- {issue}")

    print("\n" + "=" * 80)
    print("CLASSIFICATION")
    print("=" * 80)
    print(context.classification)

    print("\n" + "=" * 80)
    print("RESEARCH RESULT")
    print("=" * 80)
    print(context.research_result)

    print("\n" + "=" * 80)
    print("PRECEDENTS")
    print("=" * 80)

    for precedent in context.precedent_result.precedents:
        print(f"Title      : {precedent.title}")
        print(f"Citation   : {precedent.citation}")
        print(f"Court      : {precedent.court}")
        print(f"Year       : {precedent.year}")
        print(f"Principle  : {precedent.legal_principle}")
        print(f"Relevance  : {precedent.relevance}")
        print(f"Supports   : {precedent.supports_client}")
        print(f"Summary    : {precedent.summary}")
        print("-" * 80)

    print("\nOverall Analysis:")
    print(context.precedent_result.overall_analysis)

    print("\nConfidence:")
    print(context.precedent_result.confidence)


if __name__ == "__main__":
    main()