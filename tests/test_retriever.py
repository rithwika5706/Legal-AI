from rag.hybrid_retriever import HybridRetriever


def main():

    retriever = HybridRetriever()

    query = "Punishment for murder"

    results = retriever.retrieve(query)

    print(f"\nRetrieved {len(results)} documents\n")

    for i, doc in enumerate(results, start=1):

        print("=" * 70)

        print(f"Result {i}")

        print(doc.metadata)

        print()

        print(doc.page_content[:400])

        print()


if __name__ == "__main__":
    main()