from agents.reasoning_agent import ReasoningAgent

from models.case_context import CaseContext
from models.document import Document

from models.research_result import (
    ResearchResult,
    LegalAuthority,
    CaseLaw,
    RetrievedChunk,
)

from models.precedent_result import (
    PrecedentResult,
    CasePrecedent,
)


def main():

    context = CaseContext(
        prompt="My landlord refused to return my security deposit after the lease ended.",

        documents=[
            Document(
                filename="lease.pdf",
                file_type="pdf",
                source="pdf",
                page=1,
                upload_order=1,
                text="""
The tenant paid a security deposit before moving in.

The lease has ended.

The landlord has refused to return the security deposit.

No written explanation or deduction statement was provided.
""",
            )
        ],

        combined_text="""
The tenant paid a security deposit before moving in.

The lease has ended.

The landlord has refused to return the security deposit.

No written explanation or deduction statement was provided.
""",

        metadata={},

        rag_results="",
    )

    research = ResearchResult(
        authorities=[
            LegalAuthority(
                title="Indian Contract Act, 1872",
                section="Section 73",
                explanation="Provides compensation for loss caused by breach of contract.",
                source="Indian Contract Act",
            ),
            LegalAuthority(
                title="Transfer of Property Act, 1882",
                section="Section 106",
                explanation="Deals with termination of certain leases.",
                source="Transfer of Property Act",
            ),
        ],

        case_laws=[
            CaseLaw(
                case_name="Example Case",
                citation="(2022) 1 SCC 100",
                principle="Security deposits should be returned unless lawful deductions are established.",
            )
        ],

        legal_principles=[
            "A landlord must justify deductions from a security deposit.",
            "Contractual obligations continue after termination of a lease.",
        ],

        retrieved_chunks=[
            RetrievedChunk(
                source="lease.pdf",
                content="The tenant paid a refundable security deposit before the tenancy began.",
                score=0.96,
            ),
            RetrievedChunk(
                source="Transfer of Property Act",
                content="Rights and obligations of lessor and lessee after termination.",
                score=0.91,
            ),
        ],

        confidence=0.94,
    )

    precedents = PrecedentResult(
        precedents=[
            CasePrecedent(
                title="Example Case",
                citation="(2022) 1 SCC 100",
                court="Supreme Court of India",
                year=2022,
                legal_principle="A landlord cannot retain a security deposit without lawful justification.",
                relevance="Supports the tenant's claim for refund of the security deposit.",
                summary="The Court held that security deposits must be returned unless valid deductions are proven.",
                supports_client=True,
            )
        ],

        overall_analysis=(
            "The precedent strongly supports the tenant's claim that "
            "a landlord must justify any deduction before retaining "
            "a security deposit."
        ),

        confidence=0.93,
    )

    agent = ReasoningAgent()

    result = agent.analyze(
        context=context,
        research=research,
        precedents=precedents,
    )

    print("=" * 80)
    print("LEGAL REASONING RESULT")
    print("=" * 80)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()