from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader


class LegalDocumentLoader:
    """
    Loads all legal PDFs from the data directory while attaching metadata.
    """

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)

    def load(self) -> List[Document]:
        documents = []

        categories = [
            "acts",
            "rules",
            "codes",
        ]

        for category in categories:

            folder = self.data_dir / category

            if not folder.exists():
                print(f"Skipping missing folder: {folder}")
                continue

            pdf_files = sorted(folder.glob("*.pdf"))

            print(f"Loading {len(pdf_files)} PDFs from {category}")

            for pdf in pdf_files:

                loader = PyPDFLoader(str(pdf))

                pages = loader.load()

                for page in pages:

                    page.metadata.update(
                        {
                            "category": category,
                            "title": pdf.stem,
                            "source_file": pdf.name,
                        }
                    )

                    documents.append(page)

        print(f"\nLoaded {len(documents)} pages.")

        return documents