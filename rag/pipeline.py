from rag.hybrid_retriever import HybridRetriever
from rag.reranker import LegalReranker
from rag.context_builder import LegalContextBuilder


class LegalRAG:
    """
    Complete Legal RAG pipeline.

    Flow:
    Query
      ↓
    Hybrid Retrieval
      ↓
    Reranking
      ↓
    Context Building
      ↓
    LLM-ready context
    """

    def __init__(
        self,
        retrieve_k: int = 10,
        final_k: int = 5,
    ):

        self.retrieve_k = retrieve_k
        self.final_k = final_k

        self.retriever = HybridRetriever(
            vector_k=retrieve_k,
            bm25_k=retrieve_k,
        )

        self.reranker = LegalReranker()

        self.context_builder = LegalContextBuilder()


    def search(
        self,
        query: str,
    ) -> str:

        # Step 1: Retrieve
        documents = self.retriever.retrieve(
            query
        )


        # Step 2: Rerank
        ranked_documents = self.reranker.rerank(
            query,
            documents,
            top_k=self.final_k,
        )


        # Step 3: Build Context
        context = self.context_builder.build(
            ranked_documents
        )


        return context