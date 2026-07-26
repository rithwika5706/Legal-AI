from crewai import Crew, Process, Task
from langchain_core.documents import Document
from agents.query_generator import QueryGeneratorAgent
from agents.researcher import ResearchAgent
from models.case_context import CaseContext
from models.research_result import ResearchResult
from rag.hybrid_retriever import HybridRetriever


class ResearchCrew:

    def __init__(self):
        self.query_generator = QueryGeneratorAgent()
        self.agent = ResearchAgent()
        self.retriever = HybridRetriever()

    def _retrieve_documents(
        self,
        queries: list[str],
    ) -> tuple[str, list[Document]]:

        all_docs = []

        for query in queries:
            docs = self.retriever.retrieve(query)
            all_docs.extend(docs)

        # Remove duplicates
        seen = set()
        unique_docs = []

        for doc in all_docs:

            key = (
                doc.metadata.get("source", ""),
                doc.page_content.strip(),
            )

            if key in seen:
                continue

            seen.add(key)
            unique_docs.append(doc)

        # Sort by score (if available)
        unique_docs.sort(
            key=lambda d: d.metadata.get("score", 0),
            reverse=True,
        )

        # Build context
        chunks = []

        for doc in unique_docs:

            source = doc.metadata.get("source", "Unknown")
            score = doc.metadata.get("score")

            header = f"Source: {source}"

            if score is not None:
                header += f" | Score: {score:.3f}"

            chunks.append(
                f"{header}\n{doc.page_content}"
            )

        retrieved_context = "\n\n".join(chunks)

        return retrieved_context, unique_docs

    def run(
        self,
        context: CaseContext,
    ) -> ResearchResult:

        queries = self.query_generator.run(context)

        retrieved_context, _ = self._retrieve_documents(
            queries
        )

        context.rag_results = retrieved_context

        return self.agent.run(
            context=context,
            retrieved_context=retrieved_context,
        )