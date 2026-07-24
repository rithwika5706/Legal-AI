import os
import pickle
from typing import List

from rank_bm25 import BM25Okapi
from langchain_core.documents import Document


class LegalBM25Store:
    """
    BM25 keyword search over document chunks.
    """

    def __init__(
        self,
        index_path: str = "database/bm25.pkl",
    ):
        self.index_path = index_path

        self.documents = []
        self.bm25 = None

    def build(self, documents: List[Document]):

        self.documents = documents

        tokenized_docs = [
            doc.page_content.lower().split()
            for doc in documents
        ]

        self.bm25 = BM25Okapi(tokenized_docs)

        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)

        with open(self.index_path, "wb") as f:
            pickle.dump(
                {
                    "documents": self.documents,
                    "bm25": self.bm25,
                },
                f,
            )

        print(f"BM25 index created with {len(documents)} chunks.")

    def load(self):

        with open(self.index_path, "rb") as f:

            data = pickle.load(f)

        self.documents = data["documents"]
        self.bm25 = data["bm25"]

    def search(
        self,
        query: str,
        k: int = 5,
    ) -> List[Document]:

        tokens = query.lower().split()

        scores = self.bm25.get_scores(tokens)

        ranked = sorted(
            zip(scores, self.documents),
            reverse=True,
            key=lambda x: x[0],
        )

        return [doc for _, doc in ranked[:k]]

    def exists(self):

        return os.path.exists(self.index_path)