from rag.loader import LegalDocumentLoader
from rag.splitter import LegalDocumentSplitter
from rag.vector_store import LegalVectorStore


def main():

    loader = LegalDocumentLoader()
    docs = loader.load()

    splitter = LegalDocumentSplitter()
    chunks = splitter.split(docs)

    store = LegalVectorStore()

    if store.count() == 0:
        print("Creating vector database...")

        batch_size = 150
        total = len(chunks)

        total_batches = (total + batch_size - 1) // batch_size

        for start in range(0, total, batch_size):

            batch = chunks[start:start + batch_size]

            batch_number = start // batch_size + 1

            print(
                f"Embedding batch {batch_number}/{total_batches} "
                f"| Chunks {start}-{min(start + batch_size, total)}/{total}"
            )

            store.add_documents(batch)

        print("Vector database creation completed!")

    else:
        print("Vector database already exists.")

    print(f"\nTotal Indexed Chunks: {store.count()}")

    query = "Punishment for murder"

    results = store.similarity_search(query)

    print("\nResults:\n")

    for i, doc in enumerate(results, start=1):

        print("=" * 70)

        print(f"Result {i}")

        print(doc.metadata)

        print()

        print(doc.page_content[:400])

        print()


if __name__ == "__main__":
    main()