from rag.embedder import LegalEmbedder


def main():

    embedder = LegalEmbedder()

    embeddings = embedder.get_embeddings()

    vector = embeddings.embed_query(
        "Punishment for murder under Bharatiya Nyaya Sanhita"
    )

    print(f"Embedding Dimension: {len(vector)}")

    print("\nFirst 10 values:")

    print(vector[:10])


if __name__ == "__main__":
    main()