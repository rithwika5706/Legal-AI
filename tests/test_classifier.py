from crews.classifier import ClassifierCrew
from models.case_context import CaseContext
from models.analysis_result import AnalysisResult


context = CaseContext(

    prompt="Landlord did not return security deposit",

    documents=[],

    combined_text=(
        "The landlord has refused to refund the security deposit "
        "after the tenant vacated the premises."
    ),

    metadata={},


    analysis=AnalysisResult(

        summary=(
            "The landlord has refused to refund the security deposit "
            "after the tenant vacated the premises."
        ),

        parties=[
            "Tenant",
            "Landlord"
        ],

        timeline=[
            {
                "date": "Unknown",
                "event": "Tenant rented the property"
            },
            {
                "date": "Unknown",
                "event": "Tenant paid security deposit"
            },
            {
                "date": "Unknown",
                "event": "Tenant vacated the property"
            },
            {
                "date": "Unknown",
                "event": "Landlord refused to refund security deposit"
            }
        ],

        legal_domain="Property Law",

        important_facts=[
            "Security deposit was paid",
            "Tenant vacated the property",
            "Landlord did not return the deposit"
        ],

        evidence=[
            "Rental agreement",
            "Communication between tenant and landlord"
        ],

        witnesses=[],

        locations=[
            "India"
        ],

        keywords=[
            "security deposit",
            "tenant",
            "landlord",
            "rental dispute"
        ],

        confidence=0.9
    ),

    rag_results=""

)


crew = ClassifierCrew()


result = crew.run(context)


print("=" * 60)
print("CLASSIFICATION RESULT")
print("=" * 60)

print(result.model_dump_json(indent=2))