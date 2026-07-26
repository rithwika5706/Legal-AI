from rag.hybrid_retriever import HybridRetriever
from rag.reranker import LegalReranker
from rag.context_builder import LegalContextBuilder


def main():

    query = "Punishment for murder"


    retriever = HybridRetriever()

    docs = retriever.retrieve(query)


    reranker = LegalReranker()

    ranked_docs = reranker.rerank(
        query,
        docs,
        top_k=5
    )


    builder = LegalContextBuilder()


    context = builder.build(
        ranked_docs
    )


    print(context)



if __name__ == "__main__":
    main()