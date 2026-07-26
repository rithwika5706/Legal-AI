from rag.hybrid_retriever import HybridRetriever
from rag.reranker import LegalReranker


def main():

    query = "Punishment for murder"

    retriever = HybridRetriever()

    docs = retriever.retrieve(query)

    print(f"Before reranking: {len(docs)}")

    reranker = LegalReranker()

    best_docs = reranker.rerank(
        query,
        docs,
        top_k=5,
    )

    print(f"\nAfter reranking: {len(best_docs)}")

    for i, doc in enumerate(best_docs, start=1):

        print("=" * 70)

        print(f"Rank {i}")

        print(doc.metadata)

        print()

        print(doc.page_content[:350])


if __name__ == "__main__":
    main()