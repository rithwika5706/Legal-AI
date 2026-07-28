from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader


class LegalDocumentLoader:
    """
    Loads all legal PDFs from the data directory while attaching
    consistent metadata for downstream retrieval and citation.
    """

    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)

    def load(self) -> List[Document]:

        documents: List[Document] = []

        categories = [
            "acts",
            "rules",
            "codes",
        ]

        total_pdfs = 0

        for category in categories:

            folder = self.data_dir / category

            if not folder.exists():
                print(f"Skipping missing folder: {folder}")
                continue

            pdf_files = sorted(folder.glob("*.pdf"))

            print(f"Loading {len(pdf_files)} PDFs from '{category}'...")

            total_pdfs += len(pdf_files)

            for pdf in pdf_files:

                try:

                    loader = PyPDFLoader(str(pdf.resolve()))
                    pages = loader.load()

                except Exception as e:

                    print(f"Failed to load '{pdf.name}': {e}")
                    continue

                for page in pages:

                    metadata = page.metadata or {}

                    metadata.update(
                        {
                            # Category
                            "category": category,

                            # Human-readable title
                            "title": pdf.stem,

                            # Filename
                            "source": pdf.name,

                            # Backward compatibility
                            "source_file": pdf.name,

                            # Absolute file path
                            "file_path": str(pdf.resolve()),

                            # Unique identifier
                            "document_id": pdf.stem,

                            # Page numbers start from 1
                            "page": metadata.get("page", 0) + 1,

                            # Placeholder for future section extraction
                            "section": metadata.get("section"),

                            # Document type
                            "document_type": category,
                        }
                    )

                    page.metadata = metadata

                    documents.append(page)

        print("-" * 60)
        print(f"Loaded {total_pdfs} PDF(s).")
        print(f"Loaded {len(documents)} page(s).")
        print("-" * 60)

        return documents