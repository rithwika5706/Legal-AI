from rag.loader import LegalDocumentLoader
from rag.splitter import LegalDocumentSplitter
from rag.bm25_store import LegalBM25Store


def main():

    loader = LegalDocumentLoader()
    docs = loader.load()

    splitter = LegalDocumentSplitter()
    chunks = splitter.split(docs)

    bm25 = LegalBM25Store()

    if not bm25.exists():

        print("Building BM25 index...")

        bm25.build(chunks)

    else:

        print("Loading BM25 index...")

        bm25.load()

    results = bm25.search(
        "Punishment for murder",
        k=5,
    )

    print()

    for i, doc in enumerate(results):

        print("=" * 70)

        print(i + 1)

        print(doc.metadata)

        print()

        print(doc.page_content[:400])

        print()


if __name__ == "__main__":
    main()