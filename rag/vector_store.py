from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_chroma import Chroma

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

        Path(persist_directory).mkdir(parents=True, exist_ok=True)

        self.embeddings = LegalEmbedder().get_embeddings()

        self.db = Chroma(
            collection_name=self.collection_name,
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings,
        )

    def add_documents(self, documents: List[Document]):

        if not documents:
            print("No documents to add.")
            return

        self.db.add_documents(documents)

        print(f"Indexed {len(documents)} chunks.")

    def similarity_search(
        self,
        query: str,
        k: int = 5,
    ) -> List[Document]:

        return self.db.similarity_search(query, k=k)

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
    ):

        return self.db.similarity_search_with_score(query, k=k)

    def count(self):

        return self.db._collection.count()