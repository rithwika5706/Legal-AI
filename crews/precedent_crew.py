from crewai import Crew, Process, Task

from agents.precedent_agent import PrecedentAgent
from models.case_context import CaseContext
from models.precedent_result import PrecedentResult
from rag.hybrid_retriever import HybridRetriever


class PrecedentCrew:

    def __init__(self):
        self.agent = PrecedentAgent()
        self.retriever = HybridRetriever()

    def _build_search_query(
        self,
        context: CaseContext,
    ) -> str:

        query_parts = [
            f"Case Summary:\n{context.case_summary}",
        ]

        if context.legal_issues:
            query_parts.append(
                "Legal Issues:\n" +
                "\n".join(f"- {issue}" for issue in context.legal_issues)
            )

        if context.research_result:
            query_parts.append(
                f"Research Findings:\n{context.research_result}"
            )

        query_parts.append(
            """
Find judicial precedents discussing:
- Relevant legal principles
- Interpretation of applicable statutes
- Similar factual situations
- Supreme Court and High Court decisions
"""
        )

        return "\n\n".join(query_parts)

    def run(
        self,
        context: CaseContext,
    ) -> PrecedentResult:

        query = self._build_search_query(context)

        retrieved_documents = self.retriever.retrieve(query)

        documents = [
            doc.page_content
            for doc in retrieved_documents
        ]

        result = self.agent.run(
            context=context,
            retrieved_documents=documents,
        )

        return result