from rag.hybrid_retriever import HybridRetriever

from agents.precedent_agent import PrecedentAgent
from models.case_context import CaseContext
from models.precedent_result import PrecedentResult


class PrecedentCrew:

    def __init__(self):
        self.agent = PrecedentAgent()
        self.retriever = HybridRetriever()

    def _build_search_query(
        self,
        context: CaseContext,
    ) -> str:

        summary = (
            context.analysis.summary
            if context.analysis
            else context.prompt
        )

        classification = ""

        if context.classification:
            classification = (
                context.classification.model_dump_json(
                    indent=2
                )
            )

        query = f"""
Case Summary

{summary}

----------------------------------------

Case Classification

{classification}

----------------------------------------

Find judicial precedents involving:

- Similar facts
- Similar legal issues
- Applicable statutes
- Supreme Court decisions
- High Court decisions
"""

        return query

    def run(
        self,
        context: CaseContext,
    ) -> PrecedentResult:

        query = self._build_search_query(
            context
        )

        retrieved_documents = self.retriever.retrieve(
            query
        )

        documents = [
            doc.page_content
            for doc in retrieved_documents
        ]

        return self.agent.run(
            context=context,
            retrieved_documents=documents,
        )