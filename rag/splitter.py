from typing import List

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class LegalDocumentSplitter:
    """
    Splits legal documents into overlapping chunks while preserving metadata.
    """

    def __init__(
        self,
        chunk_size: int = 800,
        chunk_overlap: int = 150,
    ):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ],
        )

    def split(self, documents: List[Document]) -> List[Document]:

        chunks = self.splitter.split_documents(documents)

        print(f"Created {len(chunks)} chunks.")

        return chunks