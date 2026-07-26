from typing import List

from langchain_core.documents import Document

from rag.vector_store import LegalVectorStore
from rag.bm25_store import LegalBM25Store


class HybridRetriever:
    """
    Hybrid Retriever combining BM25 and Chroma search.
    """

    def __init__(
        self,
        vector_k: int = 5,
        bm25_k: int = 5,
    ):
        self.vector_k = vector_k
        self.bm25_k = bm25_k

        self.vector_store = LegalVectorStore()

        self.bm25_store = LegalBM25Store()
        self.bm25_store.load()

    def retrieve(
        self,
        query: str,
    ) -> List[Document]:

        vector_results = self.vector_store.similarity_search(
            query,
            k=self.vector_k,
        )

        bm25_results = self.bm25_store.search(
            query,
            k=self.bm25_k,
        )

        merged = []

        seen = set()

        for doc in vector_results + bm25_results:

            key = (
                doc.metadata.get("source_file"),
                doc.metadata.get("page"),
                doc.page_content[:100],
            )

            if key not in seen:
                seen.add(key)
                merged.append(doc)

        return merged