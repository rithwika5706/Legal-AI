from agents.draft import DraftAgent

from models.case_context import CaseContext
from models.document import Document
from models.reasoning_result import ReasoningResult
from models.precedent_result import (
    PrecedentResult,
    CasePrecedent
)


def main():

    agent = DraftAgent()


    context = CaseContext(
        prompt="My landlord did not return my security deposit.",

        documents=[
            Document(
                filename="lease.pdf",
                file_type="pdf",
                source="pdf",
                page=1,
                upload_order=1,
                text="""
Rental agreement between tenant and landlord.
Contains security deposit terms.
"""
            ),

            Document(
                filename="chat.png",
                file_type="png",
                source="ocr",
                page=1,
                upload_order=2,
                text="""
Conversation showing landlord refused
to return the security deposit.
"""
            )
        ],

        combined_text="""
Tenant rented a residential property.
Landlord collected security deposit.
After termination of tenancy, landlord failed
to return the deposit.
Tenant seeks recovery.
""",

        metadata={
            "case_type": "security deposit dispute"
        }
    )


    reasoning = ReasoningResult(
        legal_issues=[
            "Failure to return security deposit",
            "Possible breach of rental agreement"
        ],

        reasoning="""
The landlord appears to have retained the security deposit
without providing valid justification.

Applicable tenancy laws may require refund
subject to legitimate deductions.
""",

        conclusion="""
Tenant may have a claim for recovery
of the security deposit.
""",

        risks=[
            "Lease deduction clauses are unknown",
            "Evidence of property condition is unavailable"
        ]
    )


    precedents = PrecedentResult(

        precedents=[

            CasePrecedent(
                title="Example Deposit Recovery Case",

                citation="AIR XXXX",

                court="High Court",

                year=2020,

                legal_principle="""
Security deposits must be returned unless
valid deductions are established.
""",

                relevance="""
Similar landlord-tenant dispute involving
retention of security deposit.
""",

                summary="""
Court emphasized obligation of landlord
to justify deductions.
""",

                supports_client=True
            )

        ],

        overall_analysis="""
Available precedents generally support
tenant recovery where landlord fails to
justify withholding deposit.
""",

        confidence=0.75
    )


    result = agent.run(
        context=context,
        reasoning=reasoning,
        precedents=precedents
    )


    print("=" * 60)
    print(result.title)

    print("=" * 60)

    print(result.document)

    print("=" * 60)

    print("Disclaimer:")
    print(result.disclaimer)


if __name__ == "__main__":
    main()