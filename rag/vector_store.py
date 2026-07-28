from pathlib import Path
from typing import List

from langchain_chroma import Chroma
from langchain_core.documents import Document

from models.research_result import RetrievedChunk
from rag.embedder import LegalEmbedder


class LegalVectorStore:
    """
    Handles Chroma vector database operations.
    """

    def __init__(
        self,
        persist_directory: str = "database/chroma",
        collection_name: str = "legal_documents",
    ):

        self.persist_directory = persist_directory
        self.collection_name = collection_name

        Path(self.persist_directory).mkdir(
            parents=True,
            exist_ok=True,
        )

        self.embeddings = LegalEmbedder().get_embeddings()

        self.db = Chroma(
            collection_name=self.collection_name,
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings,
        )

    # ---------------------------------------------------------
    # Add Documents
    # ---------------------------------------------------------

    def add_documents(self, documents: List[Document]) -> None:

        if not documents:
            print("No documents to add.")
            return

        try:
            self.db.add_documents(documents)
            print(f"Indexed {len(documents)} chunks.")

        except Exception as e:
            print(f"Error indexing documents: {e}")

    # ---------------------------------------------------------
    # Similarity Search
    # ---------------------------------------------------------

    def similarity_search(
        self,
        query: str,
        k: int = 5,
    ) -> List[Document]:

        try:
            return self.db.similarity_search(
                query,
                k=k,
            )

        except Exception as e:
            print(f"Similarity search failed: {e}")
            return []

    # ---------------------------------------------------------
    # Similarity Search with Scores
    # ---------------------------------------------------------

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
    ) -> List[RetrievedChunk]:

        try:

            results = self.db.similarity_search_with_score(
                query,
                k=k,
            )

        except Exception as e:

            print(f"Similarity search with score failed: {e}")
            return []

        retrieved_chunks = []

        for document, score in results:

            metadata = document.metadata or {}

            retrieved_chunks.append(

                RetrievedChunk(

                    source=metadata.get(
                        "source",
                        "Unknown",
                    ),

                    content=document.page_content,

                    page=metadata.get(
                        "page",
                        0,
                    ),

                    section=metadata.get(
                        "section",
                        "",
                    ),

                    score=float(score),

                )

            )

        return retrieved_chunks

    # ---------------------------------------------------------
    # Collection Count
    # ---------------------------------------------------------

    def count(self) -> int:

        try:
            return self.db._collection.count()

        except Exception:
            return 0